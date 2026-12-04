#!/usr/bin/env python
# coding: utf-8

# # CHE120 Assignment 4: Finding a Meeting Time for Your Game Project
# **Name:** Moiz Mansuri  
# **Student ID:** 21248176

# ## Problem Overview and Meeting Rules
# This notebook determines valid one-hour meeting windows for a student game-project group based on each member's busy intervals.
# 
# * **Search window:** Monday through Friday from `09:00` to `17:00`, checking one-hour slots starting on the hour (the final option each day is `16:00` to `17:00`).
# * **Time format and busy periods:** Times are given in 24-hour `HH:MM` format, and busy periods may start or end between whole hours while staying inside a single day.
# * **Overlap rule:** A student is unavailable if a meeting starts before a busy period ends *and* ends after that busy period starts. Meetings touching a busy period's start or end boundary are allowed.
# * **Empty schedules:** A student with no busy periods (`[]` or `()`) is free across all candidate slots, and a group with no common availability returns no meeting times.

# ## 1. `time_to_minutes(time_string)`
# Converts a 24-hour `"HH:MM"` string into total integer minutes since midnight by splitting on `":"`, converting hours and minutes to integers, and adding `hours * 60` to `minutes`.

# In[1]:


def time_to_minutes(time_string):
    '''
    (str) --> int
    A function that converts a time string to the number of minutes since midnight

    time_to_minutes("09:00")
    >>> 540
    time_to_minutes("13:30")
    >>> 810
    time_to_minutes("00:00")
    >>> 0
    '''
    #seperate the hours and minutes and convert each to integers
    time_list = time_string.split(":")
    hours = int(time_list[0])
    minutes = int(time_list[-1])

    #convert hours to minutes
    hours *= 60

    #return the minutes since midnight (the sum of hours and minutes)
    return hours + minutes


# In[2]:


print("09:00 ->", time_to_minutes("09:00"))  # 540
print("13:30 ->", time_to_minutes("13:30"))  # 810
print("00:00 ->", time_to_minutes("00:00"))  # 0
print("17:00 ->", time_to_minutes("17:00"))  # 1020
print("23:59 ->", time_to_minutes("23:59"))  # 1439
print("10:30 ->", time_to_minutes("10:30"))  # 630


# ### Results and Boundary Cases (`time_to_minutes`)
# * **Day boundaries:** `"00:00"` returns `0` and `"23:59"` returns `1439`, covering the start and end of a 24-hour day.
# * **Search window & mid-hour times:** `"17:00"` returns `1020` and `"10:30"` returns `630`, confirming mid-hour minutes are preserved accurately.

# ## 2. `minutes_to_time(minutes)`
# Converts an integer number of minutes since midnight back into `"HH:MM"` format using `divmod(minutes, 60)` and prepending a `"0"` to any single-digit hour or minute string.

# In[3]:


def minutes_to_time(minutes):
    '''
    (int) --> str
    A function that converts minutes since midnight into an HH:MM string

    minutes_to_time(540)
    >>> "09:00"
    minutes_to_time(810)
    >>> "13:30"
    minutes_to_time(0)
    >>> "00:00"
    '''
    #seperate the whole hours, find leftover minutes, and convert to strings
    hours, minutes = (divmod(minutes, 60))
    hours_str, minutes_str = str(hours), str(minutes)

    #add leading zeros where necessary
    if len(hours_str) == 1:
        hours_str = "0" + hours_str
    if len(minutes_str) == 1:
        minutes_str = "0" + minutes_str

    #return in HH:MM format
    return hours_str + ":" + minutes_str


# In[4]:


print("540 ->", minutes_to_time(540))    # "09:00"
print("810 ->", minutes_to_time(810))    # "13:30"
print("0 ->", minutes_to_time(0))        # "00:00"
print("5 ->", minutes_to_time(5))        # "00:05" (single-digit minute)
print("545 ->", minutes_to_time(545))    # "09:05" (single-digit hour & minute)
print("1439 ->", minutes_to_time(1439))  # "23:59"


# ### Results and Boundary Cases (`minutes_to_time`)
# * **Zero-padding:** `5` produces `"00:05"` and `545` produces `"09:05"`, verifying leading zeros when either or both values have one digit.
# * **Day boundaries:** `0` returns `"00:00"` and `1439` returns `"23:59"`, matching the inverse of `time_to_minutes`.

# ## 3. `is_student_free(schedule, day, start, stop)`
# Checks whether a single student has any busy period on `day` that overlaps `[start, stop)` (given in minutes since midnight), calling `time_to_minutes()` on each matching period.

# In[5]:


def is_student_free(schedule, day, start, stop):
    '''
    (list, str, int, int) --> bool

    A function that determines whether one student is free for the entire proposed meeting

    is_student_free(schedule, "Monday", 600, 660)
    >>> False
    is_student_free(schedule, "Monday", 660, 720)
    >>> True
    is_student_free(schedule, "Tuesday", 540, 600)
    >>> True
    '''

    for period in schedule:
        if period[0] == day: #only considers the periods on the specificied weekday handles multiple busy periods on the same day
            start_busy = time_to_minutes(period[1])
            stop_busy = time_to_minutes(period[-1])
            if start < stop_busy and stop > start_busy:
                return False
    #if there is not conflict including empty lists then the student is free
    return True


# In[6]:


student_sched = [
    ("Monday", "09:00", "11:00"),
    ("Monday", "10:30", "11:30"),
    ("Wednesday", "14:00", "15:00"),
]

# Partial overlap (busy 10:30-11:30 -> 630-690; meeting 10:00-11:00 -> 600-660)
print("Partial overlap:", is_student_free(student_sched, "Monday", 600, 660))        # False

# Touching boundaries (meeting ends at 540 when 09:00 busy starts, or starts at 690 when 11:30 busy ends)
print("Touches start:", is_student_free(student_sched, "Monday", 480, 540))          # True
print("Touches end:", is_student_free(student_sched, "Monday", 690, 750))            # True

# Different weekday with no conflicts
print("Free weekday:", is_student_free(student_sched, "Thursday", 540, 600))         # True

# Empty schedule
print("Empty list:", is_student_free([], "Monday", 540, 600))                       # True
print("Empty tuple:", is_student_free((), "Monday", 540, 600))                       # True


# ### Results and Boundary Cases (`is_student_free`)
# * **Touching boundaries:** `[480, 540)` ending when `09:00–11:00` starts and `[690, 750)` starting when `10:30–11:30` ends both return `True` because strict `<` and `>` allow boundary contact.
# * **Partial overlap:** `[600, 660)` against `10:30–11:30` (`630–690`) satisfies both `start < stop_busy` and `stop > start_busy`, returning `False`.
# * **Empty schedules & other weekdays:** Empty list `[]`, empty tuple `()`, and `"Thursday"` all return `True`.

# ## 4. `is_group_free(schedules, day, start, stop)`
# Checks every student schedule in `schedules` by calling `is_student_free()`, returning `False` as soon as one student has a conflict and `True` only if all students are available.

# In[7]:


def is_group_free(schedules, day, start, stop):
    '''
    (list, str, int, int) --> bool

    A function that determines whether every student is free for the proposed meeting

    is_group_free(schedules, "Monday", 660, 720)
    >>> True
    is_group_free(schedules, "Monday", 720, 780)
    >>> False
    is_group_free(schedules, "Tuesday", 540, 600)
    >>> True
    '''
    #the number of lists, in schedules is the number of students
    for student in schedules:
        if not is_student_free(student, day, start, stop):
            return False
    return True


# In[8]:


sched_a = [("Monday", "09:00", "11:00"), ("Monday", "10:30", "11:30")]
sched_b = [("Monday", "13:00", "14:00")]
sched_empty = []

# Only one member has a conflict (sched_a busy 10:30-11:30, sched_b free 11:00-12:00)
print("One member conflict:", is_group_free([sched_a, sched_b], "Monday", 660, 720))  # False

# Touching boundary across group (sched_b busy 13:00-14:00 -> 780-840; meeting 14:00-15:00 -> 840-900)
print("Touching group slot:", is_group_free([sched_a, sched_b], "Monday", 840, 900))  # True

# Different weekday with no conflicts
print("Free day for group:", is_group_free([sched_a, sched_b], "Friday", 540, 600))   # True

# Group with empty schedule
print("Empty schedule group:", is_group_free([sched_empty, sched_b], "Monday", 600, 660)) # True


# ### Results and Boundary Cases (`is_group_free`)
# * **Single-member conflict:** `[660, 720)` on Monday returns `False` because `sched_a` is busy until `11:30` (`690`) even though `sched_b` is free.
# * **Touching group boundary, free day & empty schedule:** `[840, 900)` touching `13:00–14:00` (`780–840`), `"Friday"`, and a group containing `sched_empty` all return `True`.

# ## 5. `find_meeting_times(schedules)`
# Iterates through Monday–Friday and one-hour start times from `540` (`09:00`) to `960` (`16:00`) in steps of `60`, using `is_group_free()` and `minutes_to_time()` to collect valid `(day, start_time, stop_time)` tuples in chronological order.

# In[9]:


def find_meeting_times(schedules):
    '''
    (list) --> list

    A function that finds every one-hour meeting option that works for the whole group. Lists results in MOnday-Friday order and earliest-to-latest with each day.
    '''

    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    day_start = time_to_minutes("09:00")
    day_stop = time_to_minutes("17:00")
    meeting_times = []

    #Uses the weekdays list to loop through each one
    for day in weekdays:
        for start in range(day_start, day_stop, 60): #sets the start time to range of the day, starting at the hour range automatically akes the last meeting start at 16:00
            stop = start + 60
            if is_group_free(schedules, day, start, stop):
                meeting_times.append((day, minutes_to_time(start), minutes_to_time(stop))) #add meeting times where the group is free to the end of the list, since it goes by weekday, and by hour it is ordered correctly
    return meeting_times


# In[10]:


# Empty schedule -> all 40 one-hour slots (5 days * 8 hours)
print("Empty schedule count:", len(find_meeting_times([[]])))  # 40

# Partial overlap (10:30-11:30 blocks both 10:00-11:00 and 11:00-12:00 on Monday)
partial_group = [[("Monday", "10:30", "11:30")]]
print("Monday slots with 10:30-11:30 busy:",
      [slot for slot in find_meeting_times(partial_group) if slot[0] == "Monday"])

# Touching boundary (busy 12:00-13:00 still allows 11:00-12:00 and 13:00-14:00)
touch_group = [[("Tuesday", "12:00", "13:00")]]
print("Tuesday slots with 12:00-13:00 busy:",
      [slot for slot in find_meeting_times(touch_group) if slot[0] == "Tuesday"])

# Only one member has a conflict (student 2 busy Monday 09:00-17:00, student 1 has no busy periods)
one_busy_group = [
    [],
    [("Monday", "09:00", "17:00")],
]
print("One member busy Monday:",
      [slot for slot in find_meeting_times(one_busy_group) if slot[0] == "Monday"])

# No common meeting time (one student busy 09:00-17:00 every weekday Mon-Fri)
no_time_group = [
    [
        ("Monday", "09:00", "17:00"),
        ("Tuesday", "09:00", "17:00"),
        ("Wednesday", "09:00", "17:00"),
        ("Thursday", "09:00", "17:00"),
        ("Friday", "09:00", "17:00"),
    ],
    [],
]
print("No common time:", find_meeting_times(no_time_group))  # []


# ### Results and Boundary Cases (`find_meeting_times`)
# * **Full search window & last slot:** An empty schedule `[[]]` yields all `40` slots (`5` days × `8` hours from `09:00–10:00` through `16:00–17:00`), confirming `range(..., 1020, 60)` stops at `16:00–17:00`.
# * **Partial overlap vs. touching slot:** A `10:30–11:30` busy period on Monday removes both `10:00–11:00` and `11:00–12:00`, whereas a touching `12:00–13:00` busy period on Tuesday leaves `11:00–12:00` and `13:00–14:00` intact.
# * **Single-member full day & no common time:** Having one student busy `09:00–17:00` on Monday removes Monday slots, and having one student busy `09:00–17:00` every weekday Monday–Friday returns `[]`.

# ## 6. `display_meeting_times(meeting_times)`
# Prints `"No common meeting time is available."` when `meeting_times` is empty, or prints `"Possible meeting times:"` followed by each `Day: HH:MM - HH:MM` option on its own line, returning `None`.

# In[11]:


def display_meeting_times(meeting_times):
    '''
    (list) --> None

    A function that prints available meeting times in a readable format
    or a message if none exist, and returns None.

    display_meeting_times([("Monday", "12:00", "13:00")]) >>>
    Possible meeting times:
    Monday: 12:00 - 13:00
    display_meeting_times([]) >>>
    No common meeting time is available.
    '''

    if meeting_times == []:
        print("No common meeting time is available.")
    else:
        print("Possible meeting times:")
        for times in meeting_times:
            print(f"{times[0]}: {times[1]} - {times[-1]}")
    return


# In[12]:


# Empty list
display_meeting_times([])

# Single slot
display_meeting_times([("Wednesday", "14:00", "15:00")])

# Multiple consecutive and non-consecutive slots
display_meeting_times([
    ("Monday", "09:00", "10:00"),
    ("Monday", "10:00", "11:00"),
    ("Thursday", "15:00", "16:00"),
])


# ### Results and Boundary Cases (`display_meeting_times`)
# * **Empty vs. populated lists:** `[]` prints `"No common meeting time is available."`, while single-slot and multi-slot lists print the header and each entry cleanly and return `None`.

# ## Part 2: Main Program
# Runs the supplied two-student example through `find_meeting_times()` and `display_meeting_times()`.

# In[13]:


# Demonstrate a two-student group looking for a one-hour meeting.
schedules = [
[
("Monday", "09:00", "12:00"),
("Monday", "13:00", "16:00"),
("Tuesday", "09:00", "17:00"),
("Wednesday", "09:00", "15:00"),
("Thursday", "09:00", "17:00"),
("Friday", "09:00", "17:00"),
],
[
("Monday", "09:00", "11:00"),
("Monday", "14:00", "16:00"),
("Wednesday", "16:00", "17:00"),
],
]
meeting_times = find_meeting_times(schedules)
display_meeting_times(meeting_times)

