from flask import current_app, Response
from flask_login import login_user, AnonymousUserMixin
from flask_user import current_user
from model import db
from project import *
from dto import RESTRICTED
from implicits import implicits


# This test suite is dedicated for users with PREMIUMUSER role
# Tests that are applicable to PREMIUMUSER role.

def is_response(result):
    return type(result) == Response     

@implicits("app")
def login_user(user,app):
    from flask_login import login_user
    login_user(user)

#Test Case	28	Read Category.events
# Test \categories
def test_case_28_PREMIUMUSER(app, request, user1, premiumuserrole, publicevent1, category1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a category category1
        #           a public event owned by user1, of category1
        user1.role = premiumuserrole
        db.session.add(user1)
        publicevent1.owner = user1 
        publicevent1.attendants.append(user1)
        publicevent1.managedBy.append(user1)
        publicevent1.categories.append(category1)
        db.session.add(publicevent1)
        db.session.commit()
        # Log in with user1
        login_user(user1)
        # Test PREMIUMUSER accessing categories()
        result = categories()
        assert len(result.get("categories")) == 1
        assert len(result.get("categories")[0].events) == 1

# Test view_category
def test_case_28_PREMIUMUSER_1(app, request, user1, premiumuserrole, publicevent1, category1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a category category1
        #           a public event owned by user1, of category1
        user1.role = premiumuserrole
        db.session.add(user1)
        publicevent1.owner = user1 
        publicevent1.attendants.append(user1)
        publicevent1.managedBy.append(user1)
        publicevent1.categories.append(category1)
        db.session.add(publicevent1)
        db.session.commit()
        # Log in with user1
        login_user(user1)
        # Test PREMIUMUSER accessing view_category()
        result = view_category(category1.id)
        assert (len(result.get("category").events) == 1)

#Test Case	57	Read own core information
# Test /main
def test_case_57_PREMIUMUSER(app, request, user1, premiumuserrole):
    with current_app.test_request_context():
        # Scenario: a PREMIUMUSER user1
        user1.role = premiumuserrole
        db.session.add(user1)
        db.session.commit()
        # Log in with user1
        login_user(user1)
        # Test PREMIUMUSER accessing main()
        result = main()
        user_dto = result.get("user")
        assert user_dto.fullname == user1.fullname

# Test /manage_event
def test_case_57_PREMIUMUSER_1(app, request, user1, freeuserrole, premiumuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a public event owned by user1
        user1.role = premiumuserrole
        db.session.add(user1)
        publicevent1.owner = user1 
        publicevent1.attendants.append(user1)
        publicevent1.managedBy.append(user1)
        publicevent1.requesters.append(user1)
        db.session.add(publicevent1)
        db.session.commit()
        # Log in with user1
        login_user(user1)
        # Test PREMIUMUSER accessing manage_event()
        result = manage_event(publicevent1.id)
        assert len(result.get("event").attendants) == 1
        assert result.get("event").attendants[0].fullname == user1.fullname
        assert len(result.get("event").managedBy) == 1
        assert result.get("event").managedBy[0].fullname == user1.fullname

#Test Case	61	View managed events
# Test /profile
def test_case_61_PREMIUMUSER(app, request, user1, freeuserrole, premiumuserrole,
                          user2, publicevent1, category1):
    with current_app.test_request_context():
        # Scenario: a freeuser PREMIUMUSER user1, FREEUSER user2
        #           a category category1
        #           a publicevent of user2, of category1
        #           user1 is a manager of publicevent1
        user1.role = premiumuserrole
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
        # Test PREMIUMUSER accessing profile()
        result = profile()
        user_dto = result.get("user")
        subs_dto = result.get("subs")
        assert len(user_dto.manages) == 1
        assert user_dto.manages[0].title == publicevent1.title
        assert user_dto.manages[0].owner.fullname == publicevent1.owner.fullname

#Test Case	62	View attending events
# Test /profile
def test_case_62_PREMIUMUSER(app, request, user1, freeuserrole, premiumuserrole,
                          user2, publicevent1, category1):
    with current_app.test_request_context():
        # Scenario: a PREMIUMUSER user1, FREEUSER user2
        #           a category category1
        #           a publicevent of user2, of category1
        #           user1 is an attendant of publicevent1
        user1.role = premiumuserrole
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
        # Test PREMIUMUSER accessing profile()
        result = profile()
        user_dto = result.get("user")
        subs_dto = result.get("subs")
        assert len(user_dto.attends) == 1
        assert user_dto.attends[0].title == publicevent1.title
        assert user_dto.attends[0].owner.fullname == publicevent1.owner.fullname