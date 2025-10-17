# Room Booking System - Complete Flowchart

## 🏢 **SYSTEM OVERVIEW**

```
┌─────────────────────────────────────────────────────────────┐
│                   RUPP ROOM BOOKING SYSTEM                  │
│                Royal University of Phnom Penh               │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │   USER LOGIN    │
                    │   Authentication │
                    └─────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  ROLE DETECTION │
                    └─────────────────┘
                              │
                    ┌─────────┴─────────┐
                    ▼                   ▼
            ┌─────────────┐     ┌─────────────┐
            │    USER     │     │    ADMIN    │
            │    FLOW     │     │    FLOW     │
            └─────────────┘     └─────────────┘
```

---

## 👤 **USER FLOW DIAGRAM**

```
┌─────────────────┐
│   USER LOGIN    │
│   /accounts/    │
│   login/        │
└─────────────────┘
          │
          ▼
┌─────────────────┐
│  USER DASHBOARD │
│  /accounts/     │
│  dashboard/     │
└─────────────────┘
          │
          ▼
┌─────────────────────────────────────────────────────────────┐
│                    MAIN NAVIGATION                          │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐│
│  │  Home   │ │Booking  │ │ Booked  │ │Setting  │ │About Us ││
│  └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘│
└─────────────────────────────────────────────────────────────┘
          │           │           │           │           │
          ▼           ▼           ▼           ▼           ▼
    ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐
    │Dashboard│ │ Booking │ │My Books │ │Settings │ │About/   │
    │  Info   │ │ Process │ │History  │ │Profile  │ │Service  │
    └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘
```

### 📋 **DETAILED USER BOOKING FLOW**

```
                    ┌─────────────────┐
                    │   CLICK BOOK    │
                    │   /accounts/    │
                    │   booking/      │
                    └─────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  SELECT ROOM    │
                    │  View Available │
                    │     Rooms       │
                    └─────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  CHOOSE DATE    │
                    │   & TIME SLOT   │
                    └─────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │ CHECK AVAILABLE │
                    │  AJAX Request   │
                    └─────────────────┘
                              │
                    ┌─────────┴─────────┐
                    ▼                   ▼
            ┌─────────────┐     ┌─────────────┐
            │  AVAILABLE  │     │ NOT AVAILABLE│
            └─────────────┘     └─────────────┘
                    │                   │
                    ▼                   ▼
            ┌─────────────┐     ┌─────────────┐
            │FILL BOOKING │     │   CHOOSE    │
            │   DETAILS   │     │ DIFFERENT   │
            │ - Purpose   │     │ TIME/ROOM   │
            │ - Duration  │     └─────────────┘
            │ - Notes     │              │
            └─────────────┘              │
                    │                    │
                    ▼                    │
            ┌─────────────┐              │
            │   SUBMIT    │              │
            │   BOOKING   │              │
            └─────────────┘              │
                    │                    │
                    ▼                    │
            ┌─────────────┐              │
            │   BOOKING   │              │
            │   CREATED   │              │
            │ Status:     │              │
            │ "PENDING"   │              │
            └─────────────┘              │
                    │                    │
                    ▼                    │
            ┌─────────────┐              │
            │ GOOGLE CAL  │              │
            │ INTEGRATION │              │
            │ (Optional)  │              │
            └─────────────┘              │
                    │                    │
                    └────────────────────┘
```

### 📅 **USER BOOKING MANAGEMENT FLOW**

```
                    ┌─────────────────┐
                    │   MY BOOKINGS   │
                    │   /accounts/    │
                    │   booked/       │
                    └─────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  VIEW BOOKINGS  │
                    │ ┌─────────────┐ │
                    │ │  UPCOMING   │ │
                    │ │  BOOKINGS   │ │
                    │ └─────────────┘ │
                    │ ┌─────────────┐ │
                    │ │   BOOKING   │ │
                    │ │   HISTORY   │ │
                    │ └─────────────┘ │
                    └─────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  BOOKING ACTIONS│
                    └─────────────────┘
                              │
                    ┌─────────┴─────────┐
                    ▼                   ▼
            ┌─────────────┐     ┌─────────────┐
            │VIEW DETAILS │     │   CANCEL    │
            └─────────────┘     │   BOOKING   │
                    │           └─────────────┘
                    ▼                   │
            ┌─────────────┐             ▼
            │ BOOKING     │     ┌─────────────┐
            │ DETAIL PAGE │     │  24-HOUR    │
            │ - Full Info │     │   RULE      │
            │ - Cancel    │     │  VALIDATION │
            │   Option    │     └─────────────┘
            └─────────────┘             │
                                        ▼
                                ┌─────────────┐
                                │   CANCEL    │
                                │ CONFIRMATION│
                                └─────────────┘
                                        │
                                        ▼
                                ┌─────────────┐
                                │   UPDATE    │
                                │   STATUS    │
                                │ "CANCELLED" │
                                └─────────────┘
```

---

## 👨‍💼 **ADMIN FLOW DIAGRAM**

```
┌─────────────────┐
│   ADMIN LOGIN   │
│   /admin/       │
│   login/        │
└─────────────────┘
          │
          ▼
┌─────────────────┐
│ ADMIN DASHBOARD │
│ /admin/         │
│ dashboard/      │
└─────────────────┘
          │
          ▼
┌─────────────────────────────────────────────────────────────┐
│                    ADMIN NAVIGATION                         │
│ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ │
│ │Dashboard│ │  Users  │ │  Rooms  │ │Bookings │ │Settings │ │
│ └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘ │
└─────────────────────────────────────────────────────────────┘
```

### 🏠 **ADMIN DASHBOARD OVERVIEW**

```
                    ┌─────────────────┐
                    │ ADMIN DASHBOARD │
                    └─────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    STATISTICS CARDS                         │
│ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────┐ │
│ │Total Users  │ │Total Rooms  │ │Total Booking│ │Active   │ │
│ │     150     │ │      25     │ │     450     │ │Bookings │ │
│ └─────────────┘ └─────────────┘ └─────────────┘ └─────────┘ │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    RECENT ACTIVITIES                        │
│ • New booking request from User A                           │
│ • Room 204 marked as unavailable                           │
│ • User B cancelled booking for tomorrow                    │
│ • New user registration: User C                            │
└─────────────────────────────────────────────────────────────┘
```

### 👥 **ADMIN USER MANAGEMENT FLOW**

```
                    ┌─────────────────┐
                    │ USER MANAGEMENT │
                    │ /admin/users/   │
                    └─────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  USER LIST      │
                    │ - View All      │
                    │ - Search        │
                    │ - Filter        │
                    └─────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  USER ACTIONS   │
                    └─────────────────┘
                              │
            ┌─────────────────┼─────────────────┐
            ▼                 ▼                 ▼
    ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
    │   CHANGE    │ │   TOGGLE    │ │    VIEW     │
    │    ROLE     │ │   STATUS    │ │   PROFILE   │
    │ User/Admin  │ │Active/Block │ │   Details   │
    └─────────────┘ └─────────────┘ └─────────────┘
            │                 │                 │
            ▼                 ▼                 ▼
    ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
    │   UPDATE    │ │   UPDATE    │ │   DISPLAY   │
    │  DATABASE   │ │  DATABASE   │ │    INFO     │
    └─────────────┘ └─────────────┘ └─────────────┘
```

### 🏢 **ADMIN ROOM MANAGEMENT FLOW**

```
                    ┌─────────────────┐
                    │ ROOM MANAGEMENT │
                    │ /admin/rooms/   │
                    └─────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │   ROOM LIST     │
                    │ - All Rooms     │
                    │ - Availability  │
                    │ - Capacity      │
                    └─────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  ROOM ACTIONS   │
                    └─────────────────┘
                              │
    ┌─────────────────────────┼─────────────────────────┐
    ▼                         ▼                         ▼
┌─────────┐            ┌─────────────┐          ┌─────────────┐
│   ADD   │            │    EDIT     │          │   DELETE    │
│NEW ROOM │            │    ROOM     │          │    ROOM     │
└─────────┘            └─────────────┘          └─────────────┘
    │                         │                         │
    ▼                         ▼                         ▼
┌─────────┐            ┌─────────────┐          ┌─────────────┐
│  ROOM   │            │   UPDATE    │          │   CONFIRM   │
│  FORM   │            │ ROOM INFO   │          │   DELETE    │
│- Name   │            │- Name       │          │ (with checks│
│- Number │            │- Capacity   │          │ for active  │
│- Cap.   │            │- Equipment  │          │ bookings)   │
│- Equip. │            │- Image      │          └─────────────┘
│- Image  │            └─────────────┘
└─────────┘
    │
    ▼
┌─────────┐
│ SAVE TO │
│DATABASE │
└─────────┘
```

### 📊 **ADMIN BOOKING MANAGEMENT FLOW**

```
                    ┌─────────────────┐
                    │BOOKING MGMT     │
                    │/admin/bookings/ │
                    └─────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  BOOKING LIST   │
                    │ - All Bookings  │
                    │ - Status Filter │
                    │ - Date Range    │
                    └─────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │ BOOKING ACTIONS │
                    └─────────────────┘
                              │
            ┌─────────────────┼─────────────────┐
            ▼                 ▼                 ▼
    ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
    │   APPROVE   │ │   REJECT    │ │    VIEW     │
    │   BOOKING   │ │   BOOKING   │ │   DETAILS   │
    │ (Pending→   │ │ (Pending→   │ │             │
    │ Confirmed)  │ │ Cancelled)  │ │             │
    └─────────────┘ └─────────────┘ └─────────────┘
            │                 │                 │
            ▼                 ▼                 ▼
    ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
    │   UPDATE    │ │   UPDATE    │ │   SHOW      │
    │   STATUS    │ │   STATUS    │ │ FULL INFO   │
    │& SEND EMAIL │ │& SEND EMAIL │ │             │
    └─────────────┘ └─────────────┘ └─────────────┘
```

---

## 🔄 **SYSTEM INTEGRATION FLOWS**

### 📧 **EMAIL NOTIFICATION FLOW**

```
┌─────────────────┐
│ BOOKING EVENT   │
│ - Create        │
│ - Approve       │
│ - Cancel        │
│ - Reject        │
└─────────────────┘
          │
          ▼
┌─────────────────┐
│ EMAIL TRIGGER   │
│ Django Signals  │
└─────────────────┘
          │
          ▼
┌─────────────────┐
│ EMAIL SERVICE   │
│ - Template      │
│ - User Info     │
│ - Booking Info  │
└─────────────────┘
          │
          ▼
┌─────────────────┐
│   SEND EMAIL    │
│ To User & Admin │
└─────────────────┘
```

### 📅 **GOOGLE CALENDAR INTEGRATION**

```
┌─────────────────┐
│ BOOKING CREATED │
│   (Confirmed)   │
└─────────────────┘
          │
          ▼
┌─────────────────┐
│ GOOGLE CAL API  │
│ Authentication  │
└─────────────────┘
          │
          ▼
┌─────────────────┐
│  CREATE EVENT   │
│ - Title         │
│ - Time          │
│ - Location      │
│ - Description   │
└─────────────────┘
          │
          ▼
┌─────────────────┐
│  STORE EVENT    │
│ ID in Database  │
│ for future ref  │
└─────────────────┘
```

---

## 🔐 **SECURITY & VALIDATION FLOWS**

### 🛡️ **AUTHENTICATION FLOW**

```
┌─────────────────┐
│  USER ACCESS    │
│ Any Protected   │
│     Page        │
└─────────────────┘
          │
          ▼
┌─────────────────┐
│ CHECK SESSION   │
│ @login_required │
└─────────────────┘
          │
    ┌─────┴─────┐
    ▼           ▼
┌─────────┐ ┌─────────┐
│LOGGED IN│ │NOT LOGIN│
└─────────┘ └─────────┘
    │           │
    ▼           ▼
┌─────────┐ ┌─────────┐
│ ALLOW   │ │REDIRECT │
│ ACCESS  │ │TO LOGIN │
└─────────┘ └─────────┘
```

### ✅ **BOOKING VALIDATION FLOW**

```
┌─────────────────┐
│ BOOKING REQUEST │
└─────────────────┘
          │
          ▼
┌─────────────────┐
│ TIME VALIDATION │
│ - Future Date   │
│ - Business Hours│
│ - Duration      │
└─────────────────┘
          │
          ▼
┌─────────────────┐
│ ROOM VALIDATION │
│ - Availability  │
│ - Capacity      │
│ - Status        │
└─────────────────┘
          │
          ▼
┌─────────────────┐
│ USER VALIDATION │
│ - Permissions   │
│ - Conflicts     │
│ - Limits        │
└─────────────────┘
          │
    ┌─────┴─────┐
    ▼           ▼
┌─────────┐ ┌─────────┐
│ VALID   │ │INVALID  │
│ ACCEPT  │ │ REJECT  │
└─────────┘ └─────────┘
```

---

## 📱 **RESPONSIVE DESIGN FLOW**

```
┌─────────────────┐
│ USER ACCESS     │
│ Website         │
└─────────────────┘
          │
          ▼
┌─────────────────┐
│ DEVICE DETECT   │
│ CSS Media Query │
└─────────────────┘
          │
    ┌─────┴─────────────┐
    ▼                   ▼
┌─────────┐     ┌─────────────┐
│DESKTOP  │     │   MOBILE    │
│ LAYOUT  │     │   LAYOUT    │
└─────────┘     └─────────────┘
    │                   │
    ▼                   ▼
┌─────────┐     ┌─────────────┐
│ FULL    │     │ HAMBURGER   │
│ NAVBAR  │     │    MENU     │
│ SIDEBAR │     │  COLLAPSED  │
└─────────┘     └─────────────┘
```

---

## 📊 **DATABASE RELATIONSHIPS**

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│    USER     │     │   BOOKING   │     │    ROOM     │
│             │────▶│             │◀────│             │
│ - id        │     │ - id        │     │ - id        │
│ - username  │     │ - user_id   │     │ - name      │
│ - email     │     │ - room_id   │     │ - number    │
│ - role      │     │ - start_time│     │ - capacity  │
└─────────────┘     │ - end_time  │     │ - available │
                    │ - status    │     └─────────────┘
                    │ - purpose   │
                    └─────────────┘
                           │
                           ▼
                    ┌─────────────┐
                    │   GOOGLE    │
                    │  CALENDAR   │
                    │ - event_id  │
                    └─────────────┘
```

This flowchart provides a comprehensive overview of your room booking system's user flows, admin capabilities, and system integrations. Would you like me to expand on any particular section or add additional details?
