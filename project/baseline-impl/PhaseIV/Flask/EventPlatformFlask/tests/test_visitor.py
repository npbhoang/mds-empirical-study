from flask import current_app, Response
from flask_login import login_user, AnonymousUserMixin
from flask_user import current_user
from model import db
from project import *
from dto import RESTRICTED

# This test suite is dedicated for visistors
# Tests that are applicable to VISITOR role.

def is_response(result):
    return type(result) == Response  

#Test Case	20	Read Event.title of a public event
# Testing /events
def test_case_20_VISITOR(app, request, user1, freeuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a public event owned by user1
        user1.role = freeuserrole
        db.session.add(user1)
        publicevent1.owner = user1 
        publicevent1.attendants.append(user1)
        publicevent1.managedBy.append(user1)
        db.session.add(publicevent1)
        db.session.commit()
        # Test visitor accessing events():
        result = events()
        events_dto = result.get("events")
        assert len(events_dto) == 1
        assert events_dto[0].title == publicevent1.title

# Testing /view_event
def test_case_20_VISITOR_2(app, request, user1, freeuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a public event owned by user1
        user1.role = freeuserrole
        db.session.add(user1)
        publicevent1.owner = user1 
        publicevent1.attendants.append(user1)
        publicevent1.managedBy.append(user1)
        db.session.add(publicevent1)
        db.session.commit()
        # Test visitor accessing view_event(): 
        # Here, different from ActionGUI in which one can perform testing on atomic actions.
        # In Flask, we can only perform tests on endpoints.
        # This means for testing an atomic action (e.g., read a title of an event)
        # one would have to test for every possible endpoints that this action may occur.
        # In this case, our test relax the enforcement, the following validation will be performed:
        #    - in this case, one can block the access of the view_event page() using the @login_required annotation, 
        #      we validate it by checking whether the return result is a response instead of the DTO tuples.
        #    - one can also throw a SecurityException, in which we also allow.
        #    - even more, one can display the page but then hide the unauthorized information with the RESTRICTED object
        #      this is also acceptable, and since this test case concerns about public event's title,
        #      which visitor can read, we check whether the title is displayed
        try:
            result = view_event(publicevent1.id)
            assert is_response(result) or \
                   result.get("event").title == publicevent1.title
        except SecurityException:
            assert True

#Test Case	21	Read Event.title of a private event
def test_case_21_VISITOR(app, request, user1, premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a private event owned by user1
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user1 
        privateevent1.attendants.append(user1)
        privateevent1.managedBy.append(user1)
        db.session.add(privateevent1)
        db.session.commit()
        # Test visitor accessing events():
        result = events()
        events_dto = result.get("events")
        assert len(events_dto) == 0 or \
               (len(events_dto) == 1 and \
                events_dto[0].title is RESTRICTED)

# Testing /profile: no test needed because there is no user authenticated.

# Testing /view_event
def test_case_21_VISITOR_1(app, request, user1, premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a private event owned by user1
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user1 
        privateevent1.attendants.append(user1)
        privateevent1.managedBy.append(user1)
        db.session.add(privateevent1)
        db.session.commit()
        # Test visitor accessing view_event(): 
        try:
            result = view_event(privateevent1.id)
            assert is_response(result) or \
                   result.get("event").title is RESTRICTED
        except SecurityException:
            assert True

#Test Case	22	Read Event.description of a public event
# Testing /view_event
def test_case_22_VISITOR(app, request, user1, freeuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a public event owned by user1
        user1.role = freeuserrole
        db.session.add(user1)
        publicevent1.owner = user1 
        publicevent1.attendants.append(user1)
        publicevent1.managedBy.append(user1)
        db.session.add(publicevent1)
        db.session.commit()
        # Test visitor accessing view_event(): 
        try:
            result = view_event(publicevent1.id)
            assert is_response(result) or \
                   result.get("event").description == publicevent1.description
        except SecurityException:
            assert True

#Test Case	23	Read Event.description of a private event
# Testing /view_event
def test_case_23_VISITOR(app, request, user1, premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a private event owned by user1
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user1 
        privateevent1.attendants.append(user1)
        privateevent1.managedBy.append(user1)
        db.session.add(privateevent1)
        db.session.commit()
        # Test visitor accessing view_event(): 
        try:
            result = view_event(privateevent1.id)
            assert is_response(result) or \
                   result.get("event").description is RESTRICTED
        except SecurityException:
            assert True

#Test Case	24	Read Event.owner of a public event
# Test \events
def test_case_24_VISITOR(app, request, user1, freeuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a public event owned by user1
        user1.role = freeuserrole
        db.session.add(user1)
        publicevent1.owner = user1 
        publicevent1.attendants.append(user1)
        publicevent1.managedBy.append(user1)
        db.session.add(publicevent1)
        db.session.commit()
        # Test visitor accessing events():
        result = events()
        events_dto = result.get("events")
        assert len(events_dto) == 1
        assert events_dto[0].owner is RESTRICTED or \
               (events_dto[0].owner.name is RESTRICTED and \
                events_dto[0].owner.surname is RESTRICTED)

#Test Case	25	Read Event.owner of a private event
# Test \events
def test_case_25_VISITOR(app, request, user1, premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a private event owned by user1
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user1 
        privateevent1.attendants.append(user1)
        privateevent1.managedBy.append(user1)
        db.session.add(privateevent1)
        db.session.commit()
        # Test visitor accessing events():
        result = events()
        events_dto = result.get("events")
        assert len(events_dto) == 0 or \
               (len(events_dto) == 1 and \
                events_dto[0].owner is RESTRICTED or \
                (events_dto[0].owner.name is RESTRICTED and \
                 events_dto[0].owner.surname is RESTRICTED))