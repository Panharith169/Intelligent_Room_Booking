from django.core.management.base import BaseCommand
from django.core.cache import cache
from django.utils import timezone
from booking.models import Booking, Room
from django.db.models import Count


class Command(BaseCommand):
    help = 'Compute predictive analytics and cache results for dashboard'

    def add_arguments(self, parser):
        parser.add_argument('--force', action='store_true', help='Force recompute even if cache exists')

    def handle(self, *args, **options):
        force = options.get('force')
        # use the 'all' default cache key that the view will look for when no filters are passed
        cache_key = 'predictive_analytics_data:all:all:7'
        if cache.get(cache_key) and not force:
            self.stdout.write(self.style.WARNING('Cache exists. Use --force to recompute.'))
            return

        try:
            import datetime
            try:
                import pandas as pd
            except Exception:
                pd = None
            try:
                from prophet import Prophet
                has_prophet = True
            except Exception:
                has_prophet = False

            now = timezone.now()
            today = now.date()
            window_days = 180
            start_date = today - datetime.timedelta(days=window_days)
            # make start datetime at 00:00 in the current timezone
            start = timezone.make_aware(datetime.datetime.combine(start_date, datetime.time.min))

            qs = Booking.objects.filter(start_time__gte=start).select_related('room')
            if not qs.exists():
                # try using all historical bookings as a fallback
                qs = Booking.objects.select_related('room').all()
                if not qs.exists():
                    self.stdout.write(self.style.ERROR('No booking data available in the database.'))
                    raise SystemExit(1)
                else:
                    self.stdout.write(self.style.WARNING('No recent bookings in the last %s days; using all historical bookings.' % window_days))

            recent_room_counts = qs.values('room_id', 'room__name').annotate(count=Count('id')).order_by('-count')
            top_room_ids = [r['room_id'] for r in recent_room_counts[:20]]

            horizon = 7
            labels = [(today + datetime.timedelta(days=i)).isoformat() for i in range(1, horizon + 1)]
            room_predictions = {}

            for room_id in top_room_ids:
                room_name = Room.objects.filter(id=room_id).values_list('name', flat=True).first() or f'Room {room_id}'
                daily_qs = qs.filter(room_id=room_id).values('start_time__date').annotate(cnt=Count('id'))
                if pd is not None:
                    df = pd.DataFrame([{'ds': r['start_time__date'], 'y': r['cnt']} for r in daily_qs])
                    if df.empty:
                        preds = [0] * horizon
                        lower = None
                        upper = None
                    else:
                        # sanitize datetime column
                        df['ds'] = pd.to_datetime(df['ds'], errors='coerce')
                        ds_nonnull = df['ds'].dropna()
                        if ds_nonnull.empty:
                            preds = [0] * horizon
                            lower = None
                            upper = None
                        else:
                            start_date = ds_nonnull.min()
                            end_date = ds_nonnull.max()
                            if pd.isna(start_date) or pd.isna(end_date):
                                # fallback: moving average
                                window = min(7, len(df))
                                avg = int(df['y'].tail(window).mean()) if window > 0 else 0
                                preds = [avg] * horizon
                                lower = [max(0, int(avg * 0.8))] * horizon
                                upper = [int(avg * 1.2)] * horizon
                            else:
                                idx = pd.date_range(start=start_date, end=end_date)
                                df = df.set_index('ds').reindex(idx).fillna(0).rename_axis('ds').reset_index()
                                df.columns = ['ds', 'y']
                                if has_prophet:
                                    m = Prophet(seasonality_mode='additive', yearly_seasonality=False, weekly_seasonality=True, daily_seasonality=False)
                                    m.fit(df)
                                    future = m.make_future_dataframe(periods=horizon)
                                    fcst = m.predict(future)
                                    preds = fcst['yhat'][-horizon:].round().clip(lower=0).astype(int).tolist()
                                    lower = fcst['yhat_lower'][-horizon:].round().clip(lower=0).astype(int).tolist()
                                    upper = fcst['yhat_upper'][-horizon:].round().clip(lower=0).astype(int).tolist()
                                else:
                                    window = min(7, len(df))
                                    avg = int(df['y'].tail(window).mean()) if window > 0 else 0
                                    preds = [avg] * horizon
                                    lower = [max(0, int(avg * 0.8))] * horizon
                                    upper = [int(avg * 1.2)] * horizon
                else:
                    # simple weekday heuristic
                    counts_by_weekday = {i: 0 for i in range(7)}
                    for r in daily_qs:
                        d = r['start_time__date']
                        wd = d.weekday()
                        counts_by_weekday[wd] += r['cnt']
                    preds = []
                    for i in range(1, horizon + 1):
                        d = today + datetime.timedelta(days=i)
                        wd = d.weekday()
                        preds.append(int(counts_by_weekday.get(wd, 0) / max(1, (window_days / 7))))
                    lower = None
                    upper = None

                room_predictions[room_id] = {'name': room_name, 'preds': preds, 'lower': lower, 'upper': upper}

            # pick the highest-demand room
            ranked = []
            for rid, info in room_predictions.items():
                avg_pred = sum(info['preds']) / max(1, horizon)
                ranked.append((rid, avg_pred))

            ranked.sort(key=lambda x: x[1], reverse=True)
            top_room_id = ranked[0][0]
            selected = room_predictions[top_room_id]

            top_rooms = []
            for rid, info in room_predictions.items():
                avg_pred = sum(info['preds']) / max(1, horizon)
                predicted_usage = min(1.0, avg_pred / 20.0)
                top_rooms.append({'name': info['name'], 'predicted_usage': round(predicted_usage, 2)})
            top_rooms = sorted(top_rooms, key=lambda x: x['predicted_usage'], reverse=True)[:10]

            data = {'labels': labels, 'values': selected['preds'], 'selected_room': selected['name'], 'top_rooms': top_rooms}
            if selected.get('lower') is not None and selected.get('upper') is not None:
                data['confidence_intervals'] = {'lower': selected['lower'], 'upper': selected['upper']}

            cache.set(cache_key, data, 24 * 3600)
            # also write to a JSON file so web process (different process) can read it
            try:
                import json, os
                from django.conf import settings
                cache_dir = os.path.join(settings.BASE_DIR, 'predictive_cache')
                os.makedirs(cache_dir, exist_ok=True)
                file_path = os.path.join(cache_dir, f"{cache_key}.json")
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(data, f)
            except Exception:
                # non-fatal
                pass
            self.stdout.write(self.style.SUCCESS('Computed and cached predictive analytics data.'))
        except SystemExit:
            raise
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error computing predictions: {e}'))
            import traceback
            traceback.print_exc()
 