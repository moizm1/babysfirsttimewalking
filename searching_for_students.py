#!/usr/bin/env python
# coding: utf-8

# In[11]:


def are_u_string(text):
    return type(text) == str


# In[12]:


def are_u_list(set):
    return type(set) == list


# In[18]:


def create_class(list_first_names, list_last_names):
    '''
    (list, list) --> list

    A function that takes in two lists of first names and last names of students in a class, and assuming the names are in order, returns a list with the names of the students

    create_class(["Harry", "Tom"], ["Potter", "Riddle"])
    >>> ["Harry Potter", "Tom Riddle"]
    '''
    if are_u_list(list_first_names) == False or are_u_list(list_last_names) == False:
        return None
    if len(list_first_names) != len(list_last_names):
        return None
    for name in list_first_names + list_last_names:
        if not are_u_string(name) or not name.isalpha():
            return None

    list_names = []
    for i in range(len(list_first_names)):
        list_names.append(f"{list_first_names[i]} {list_last_names[i]}")

    return list_names


# In[19]:


def is_student_in_class(first_name, last_name, list_of_class_names):
    '''
    (str, str, list) --> bool

    A functiont hat return True is the sutdent name resulting from concatenating first_name and last_name is in the class names given by list_of_class_names and False otherwise.

    is_student_in_class("Harry", "Potter", ["Harry Potter", "Tom Riddle"])
    >>> True
    is_student_in_class('Hermione', 'Granger', ['Harry Potter', 'Tom Riddle'])
    >>> False
    '''
    if not are_u_string(first_name) or not are_u_string(last_name) or not are_u_list(list_of_class_names):
        return None
    if not first_name.isalpha() or not last_name.isalpha():
        return None
    for name in list_of_class_names:
        if not are_u_string(name):
            return None

    return f"{first_name} {last_name}" in list_of_class_names


# In[15]:


def index_student_in_class(full_name, list_of_class_names):
    '''
    (str, list) --> int or None

    A function that should be used to return the index only when the full_name can be found in list_of_class_names

    index_student_in_class("Tom Riddle", ["Harry Potter", "Tom Riddle"])
    >>> 1
    index_student_in_class('Hermione Granger', ['Harry Potter', 'Tom Riddle'])
    >>> None
    '''

    if are_u_string(full_name) == False or are_u_list(list_of_class_names) == False:
        return None
    for name in list_of_class_names:
        if are_u_string(name) == False:
            return None

    for name in list_of_class_names:
        if full_name == name:
            return list_of_class_names.index(name)
    return None


# In[17]:


if __name__ == "__main__":
    input_first_names = []
    input_first_names.append(input("Please input the first name of student #1: "))
    input_first_names.append(input("student #2: "))
    input_first_names.append(input("student #3: "))

    input_last_names = []
    input_last_names.append(input("Please input the last name of student #1: "))
    input_last_names.append(input("student #2: "))
    input_last_names.append(input("student #3: "))

    inputed_class = create_class(input_first_names, input_last_names)

    input_first_name = input("Please provide a student first name: ")
    input_surname = input("And the student's last name: ")
    input_full_name = f"{input_first_name} {input_surname}"

    if is_student_in_class(input_first_name, input_surname, inputed_class) == False:
        print(f"{input_full_name} is not in the class")
    else:
        print(f"{input_full_name} is in the class and is sitting at index {index_student_in_class(input_full_name, inputed_class)}")


# In[ ]:




