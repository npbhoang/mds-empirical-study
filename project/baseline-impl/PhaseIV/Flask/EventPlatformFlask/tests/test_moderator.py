from flask import current_app, Response
from flask_login import login_user, AnonymousUserMixin
from flask_user import current_user
from model import db
from project import *
from dto import RESTRICTED
from implicits import implicits

# This test suite is dedicated for users with MODERATOR role
# Tests that are applicable to MODERATOR role.

def is_response(result):
    return type(result) == Response     

@implicits("app")
def login_user(user,app):
    from flask_login import login_user
    login_user(user)

#Test Case	28	Read Category.events
# Test \categories
def test_case_28_MODERATOR(app, request, user1, moderatorrole, publicevent1, category1):
    with current_app.test_request_context():
        # Scenario: a person user1 with moderator role.
        #           a category category1
        #           a public event owned by user1, of category1
        user1.role = moderatorrole
        db.session.add(user1)
        publicevent1.owner = user1 
        publicevent1.attendants.append(user1)
        publicevent1.managedBy.append(user1)
        publicevent1.categories.append(category1)
        db.session.add(publicevent1)
        db.session.commit()
        # Log in with user1
        login_user(user1)
        # Test MODERATOR accessing categories()
        result = categories()
        assert len(result.get("categories")) == 1
        assert len(result.get("categories")[0].events) == 1

# Test view_category
def test_case_28_MODERATOR_1(app, request, user1, moderatorrole, publicevent1, category1):
    with current_app.test_request_context():
        # Scenario: a person user1 with moderator role.
        #           a category category1
        #           a public event owned by user1, of category1
        user1.role = moderatorrole
        db.session.add(user1)
        publicevent1.owner = user1 
        publicevent1.attendants.append(user1)
        publicevent1.managedBy.append(user1)
        publicevent1.categories.append(category1)
        db.session.add(publicevent1)
        db.session.commit()
        # Log in with user1
        login_user(user1)
        # Test MODERATOR accessing view_category()
        result = view_category(category1.id)
        assert (len(result.get("category").events) == 1)

#Test Case	57	Read own core information
# Test /main
def test_case_57_MODERATOR(app, request, user1, moderatorrole):
    with current_app.test_request_context():
        # Scenario: a moderator user1
        user1.role = moderatorrole
        db.session.add(user1)
        db.session.commit()
        # Log in with user1
        login_user(user1)
        # Test MODERATOR accessing main()
        result = main()
        user_dto = result.get("user")
        assert user_dto.fullname == user1.fullname

# Test /manage_event
def test_case_57_MODERATOR_1(app, request, user1, freeuserrole, moderatorrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with moderator role.
        #           a public event owned by user1
        user1.role = moderatorrole
        db.session.add(user1)
        publicevent1.owner = user1 
        publicevent1.attendants.append(user1)
        publicevent1.managedBy.append(user1)
        publicevent1.requesters.append(user1)
        db.session.add(publicevent1)
        db.session.commit()
        # Log in with user1
        login_user(user1)
        # Test MODERATOR accessing manage_event()
        result = manage_event(publicevent1.id)
        assert len(result.get("event").attendants) == 1
        assert result.get("event").attendants[0].fullname == user1.fullname
        assert len(result.get("event").managedBy) == 1
        assert result.get("event").managedBy[0].fullname == user1.fullname

#Test Case	61	View managed events
# Test /profile
def test_case_61_MODERATOR(app, request, user1, freeuserrole, moderatorrole, premiumuserrole, 
                          user2, publicevent1, category1):
    with current_app.test_request_context():
        # Scenario: a user1 with moderator role, user2 with premiumrole
        #           a category category1
        #           a publicevent of user2, of category1
        #           user1 is a manager of publicevent1
        user1.role = moderatorrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        publicevent1.owner = user2
        publicevent1.managedBy.append(user2)
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user1)
        publicevent1.attendants.append(user1)
        publicevent1.categories.append(category1)
        db.session.add(publicevent1)
        db.session.add(category1)
        db.session.commit()
        # Log in with user1
        login_user(user1)
        # Test MODERATOR accessing profile()
        result = profile()
        user_dto = result.get("user")
        subs_dto = result.get("subs")
        assert len(user_dto.manages) == 1
        assert user_dto.manages[0].title == publicevent1.title
        assert user_dto.manages[0].owner.fullname == publicevent1.owner.fullname

#Test Case	62	View attending events
# Test /profile
def test_case_62_MODERATOR(app, request, user1, freeuserrole, moderatorrole,
                          user2, publicevent1, category1):
    with current_app.test_request_context():
        # Scenario: a user1 with moderator role, user2 with premiumrole
        #           a category category1
        #           a publicevent of user2, of category1
        #           user1 is an attendant of publicevent1
        user1.role = moderatorrole
        db.session.add(user1)
        user2.role = freeuserrole
        db.session.add(user2)
        publicevent1.owner = user2
        publicevent1.managedBy.append(user2)
        publicevent1.attendants.append(user2)
        publicevent1.attendants.append(user1)
        publicevent1.categories.append(category1)
        db.session.add(publicevent1)
        db.session.add(category1)
        db.session.commit()
        # Log in with user1
        login_user(user1)
        # Test MODERATOR accessing profile()
        result = profile()
        user_dto = result.get("user")
        subs_dto = result.get("subs")
        assert len(user_dto.attends) == 1
        assert user_dto.attends[0].title == publicevent1.title
        assert user_dto.attends[0].owner.fullname == publicevent1.owner.fullname