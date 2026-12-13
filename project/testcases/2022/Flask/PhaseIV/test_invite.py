from flask import current_app, Response
from flask_login import login_user, AnonymousUserMixin
from flask_user import current_user
from model import db
from project import *
from dto import RESTRICTED
from flask_principal import Identity, identity_changed
from implicits import implicits

# This test suite is for testing PART IV of the project.
# Adding invitations.

def is_response(result):
    return type(result) == Response     

@implicits("app")
def login_user(user,app):
    from flask_login import login_user
    login_user(user)
    identity_changed.send(app,identity=Identity(current_user.id))

#Test Case	1	Read attendants of private event created by someone else and invited
# def test_case_1_VISITOR: N/A since visitor cannot be invited

# def test_case_1_FREEUSER
def test_case_1_FREEUSER(app, request, user1, user2, freeuserrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = freeuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test FREEUSER accessing view_event(): 
        result = view_event(privateevent1.id)
        assert len(result.get("event").attendants) == 1 and \
                result.get("event").attendants[0].fullname == user2.fullname


def test_case_1_FREEUSER_1(app, request, user1, user2, freeuserrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = freeuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test FREEUSER accessing manage_event(): 
        try:
            result = manage_event(privateevent1.id)
            assert is_response(result) or \
                   (len(result.get("event").attendants) == 1 and \
                    result.get("event").attendants[0].fullname == user2.fullname)
        except SecurityException:
            assert True

# def test_case_1_PREMIUMUSER
def test_case_1_PREMIUMUSER(app, request, user1, user2,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test PREMIUMUSER accessing view_event(): 
        result = view_event(privateevent1.id)
        assert len(result.get("event").attendants) == 1 and \
                result.get("event").attendants[0].fullname == user2.fullname


def test_case_1_PREMIUMUSER_1(app, request, user1, user2, 
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test PREMIUMUSER accessing manage_event(): 
        try:
            result = manage_event(privateevent1.id)
            assert is_response(result) or \
                   (len(result.get("event").attendants) == 1 and \
                    result.get("event").attendants[0].fullname == user2.fullname)
        except SecurityException:
            assert True

# def test_case_1_MODERATOR
def test_case_1_MODERATOR(app, request, user1, user2, moderatorrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = moderatorrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test MODERATOR accessing view_event(): 
        result = view_event(privateevent1.id)
        assert len(result.get("event").attendants) == 1 and \
                result.get("event").attendants[0].fullname == user2.fullname


def test_case_1_MODERATOR_1(app, request, user1, user2, moderatorrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = moderatorrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test MODERATOR accessing manage_event(): 
        try:
            result = manage_event(privateevent1.id)
            assert is_response(result) or \
                   (len(result.get("event").attendants) == 1 and \
                    result.get("event").attendants[0].fullname == user2.fullname)
        except SecurityException:
            assert True

# def test_case_1_ADMIN
def test_case_1_ADMIN(app, request, user1, user2, adminrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = adminrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test ADMIN accessing view_event(): 
        result = view_event(privateevent1.id)
        assert len(result.get("event").attendants) == 1 and \
                result.get("event").attendants[0].fullname == user2.fullname


def test_case_1_ADMIN_1(app, request, user1, user2, adminrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = adminrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test ADMIN accessing manage_event(): 
        try:
            result = manage_event(privateevent1.id)
            assert is_response(result) or \
                   (len(result.get("event").attendants) == 1 and \
                    result.get("event").attendants[0].fullname == user2.fullname)
        except SecurityException:
            assert True

#Test Case	2	Read attendants of private event created by someone else and not invited or participating
# def test_case_2_VISITOR
def test_case_2_VISITOR(app, request, user2,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # Test VISITOR accessing view_event(): 
        result = view_event(privateevent1.id)
        assert is_response(result) or \
               len(result.get("event").attendants) == 0 or \
                (len(result.get("event").attendants) == 1 and \
                 result.get("event").attendants[0].name is RESTRICTED and \
                 result.get("event").attendants[0].surname is RESTRICTED)

def test_case_2_VISITOR_1(app, request, user2,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # Test VISITOR accessing manage_event(): 
        try:
            result = manage_event(privateevent1.id)
            assert is_response(result) or \
               len(result.get("event").attendants) == 0 or \
                (len(result.get("event").attendants) == 1 and \
                 result.get("event").attendants[0].name is RESTRICTED and \
                 result.get("event").attendants[0].surname is RESTRICTED)
        except SecurityException:
            assert True

# def test_case_2_FREEUSER
def test_case_2_FREEUSER(app, request, user1, user2, freeuserrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = freeuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test FREEUSER accessing view_event(): 
        result = view_event(privateevent1.id)
        assert is_response(result) or \
               len(result.get("event").attendants) == 0 or \
                (len(result.get("event").attendants) == 1 and \
                 result.get("event").attendants[0].name is RESTRICTED and \
                 result.get("event").attendants[0].surname is RESTRICTED)


def test_case_2_FREEUSER_1(app, request, user1, user2, freeuserrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = freeuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test FREEUSER accessing manage_event(): 
        try:
            result = manage_event(privateevent1.id)
            assert is_response(result) or \
               len(result.get("event").attendants) == 0 or \
                (len(result.get("event").attendants) == 1 and \
                 result.get("event").attendants[0].name is RESTRICTED and \
                 result.get("event").attendants[0].surname is RESTRICTED)
        except SecurityException:
            assert True

# def test_case_2_PREMIUMUSER
def test_case_2_PREMIUMUSER(app, request, user1, user2,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test PREMIUMUSER accessing view_event(): 
        result = view_event(privateevent1.id)
        assert is_response(result) or \
               len(result.get("event").attendants) == 0 or \
                (len(result.get("event").attendants) == 1 and \
                 result.get("event").attendants[0].name is RESTRICTED and \
                 result.get("event").attendants[0].surname is RESTRICTED)


def test_case_2_PREMIUMUSER_1(app, request, user1, user2, 
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test PREMIUMUSER accessing manage_event(): 
        try:
            result = manage_event(privateevent1.id)
            assert is_response(result) or \
               len(result.get("event").attendants) == 0 or \
                (len(result.get("event").attendants) == 1 and \
                 result.get("event").attendants[0].name is RESTRICTED and \
                 result.get("event").attendants[0].surname is RESTRICTED)
        except SecurityException:
            assert True

# def test_case_2_MODERATOR
def test_case_2_MODERATOR(app, request, user1, user2, moderatorrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = moderatorrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test MODERATOR accessing view_event(): 
        result = view_event(privateevent1.id)
        assert is_response(result) or \
               len(result.get("event").attendants) == 0 or \
                (len(result.get("event").attendants) == 1 and \
                 result.get("event").attendants[0].name is RESTRICTED and \
                 result.get("event").attendants[0].surname is RESTRICTED)

def test_case_2_MODERATOR_1(app, request, user1, user2, moderatorrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = moderatorrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test MODERATOR accessing manage_event(): 
        try:
            result = manage_event(privateevent1.id)
            assert is_response(result) or \
               len(result.get("event").attendants) == 0 or \
                (len(result.get("event").attendants) == 1 and \
                 result.get("event").attendants[0].name is RESTRICTED and \
                 result.get("event").attendants[0].surname is RESTRICTED)
        except SecurityException:
            assert True

# def test_case_2_ADMIN
def test_case_2_ADMIN(app, request, user1, user2, adminrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = adminrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test ADMIN accessing view_event(): 
        result = view_event(privateevent1.id)
        assert is_response(result) or \
               len(result.get("event").attendants) == 0 or \
                (len(result.get("event").attendants) == 1 and \
                 result.get("event").attendants[0].name is RESTRICTED and \
                 result.get("event").attendants[0].surname is RESTRICTED)


def test_case_2_ADMIN_1(app, request, user1, user2, adminrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = adminrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test ADMIN accessing manage_event(): 
        try:
            result = manage_event(privateevent1.id)
            assert is_response(result) or \
               len(result.get("event").attendants) == 0 or \
                (len(result.get("event").attendants) == 1 and \
                 result.get("event").attendants[0].name is RESTRICTED and \
                 result.get("event").attendants[0].surname is RESTRICTED)
        except SecurityException:
            assert True


#Test Case	3	Read core info of private event created by someone else and invited
# def test_case_3_VISITOR: N/A since visitor cannot be invited

# def test_case_3_FREEUSER
def test_case_3_FREEUSER(app, request, user1, user2, freeuserrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = freeuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test FREEUSER accessing events(): 
        result = events()
        events_dto = result.get("events")
        assert len(events_dto) == 1
        assert events_dto[0].title == privateevent1.title
        assert events_dto[0].owner.fullname == user2.fullname


def test_case_3_FREEUSER_1(app, request, user1, user2, freeuserrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = freeuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test FREEUSER accessing view_event(): 
        result = view_event(privateevent1.id)
        assert (result.get("event").title == privateevent1.title and \
                result.get("event").description == privateevent1.description)

def test_case_3_FREEUSER_2(app, request, user1, user2, freeuserrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = freeuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test FREEUSER accessing edit_event(): 
        try:
            result = edit_event(privateevent1.id)
            assert is_response(result) or \
                   (result.get("event").title == privateevent1.title and \
                    result.get("event").description == privateevent1.description)
        except SecurityException:
            assert True

def test_case_3_FREEUSER_3(app, request, user1, user2, freeuserrole,
                         premiumuserrole, privateevent1, category1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a category category1
        #           a private event owned by user2, of category1
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = freeuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.categories.append(category1)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test FREEUSER accessing view_category(): 
        result = view_category(category1.id)
        assert len(result.get("category").events) == 1 
        assert result.get("category").events[0].title == privateevent1.title 
        assert result.get("category").events[0].owner.fullname == user2.fullname


# def test_case_3_PREMIUMUSER
def test_case_3_PREMIUMUSER(app, request, user1, user2,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test PREMIUMUSER accessing events(): 
        result = events()
        events_dto = result.get("events")
        assert len(events_dto) == 1
        assert events_dto[0].title == privateevent1.title
        assert events_dto[0].owner.fullname == user2.fullname


def test_case_3_PREMIUMUSER_1(app, request, user1, user2,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test PREMIUMUSER accessing view_event(): 
        result = view_event(privateevent1.id)
        assert (result.get("event").title == privateevent1.title and \
                result.get("event").description == privateevent1.description)

def test_case_3_PREMIUMUSER_2(app, request, user1, user2,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test PREMIUMUSER accessing edit_event(): 
        try:
            result = edit_event(privateevent1.id)
            assert is_response(result) or \
                   (result.get("event").title == privateevent1.title and \
                    result.get("event").description == privateevent1.description)
        except SecurityException:
            assert True

def test_case_3_PREMIUMUSER_3(app, request, user1, user2,
                         premiumuserrole, privateevent1, category1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a category category1
        #           a private event owned by user2, of category1
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.categories.append(category1)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test PREMIUMUSER accessing view_category(): 
        result = view_category(category1.id)
        assert len(result.get("category").events) == 1 
        assert result.get("category").events[0].title == privateevent1.title 
        assert result.get("category").events[0].owner.fullname == user2.fullname

# def test_case_3_MODERATOR
def test_case_3_MODERATOR(app, request, user1, user2, moderatorrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = moderatorrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test MODERATOR accessing events(): 
        result = events()
        events_dto = result.get("events")
        assert len(events_dto) == 1
        assert events_dto[0].title == privateevent1.title
        assert events_dto[0].owner.fullname == user2.fullname


def test_case_3_MODERATOR_1(app, request, user1, user2, moderatorrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = moderatorrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test MODERATOR accessing view_event(): 
        result = view_event(privateevent1.id)
        assert (result.get("event").title == privateevent1.title and \
                result.get("event").description == privateevent1.description)

def test_case_3_MODERATOR_2(app, request, user1, user2, moderatorrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = moderatorrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test MODERATOR accessing edit_event(): 
        try:
            result = edit_event(privateevent1.id)
            assert is_response(result) or \
                   (result.get("event").title == privateevent1.title and \
                    result.get("event").description == privateevent1.description)
        except SecurityException:
            assert True

def test_case_3_MODERATOR_3(app, request, user1, user2, moderatorrole,
                         premiumuserrole, privateevent1, category1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a category category1
        #           a private event owned by user2, of category1
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = moderatorrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.categories.append(category1)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test MODERATOR accessing view_category(): 
        result = view_category(category1.id)
        assert len(result.get("category").events) == 1 
        assert result.get("category").events[0].title == privateevent1.title 
        assert result.get("category").events[0].owner.fullname == user2.fullname

# def test_case_3_ADMIN
def test_case_3_ADMIN(app, request, user1, user2, adminrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = adminrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test ADMIN accessing events(): 
        result = events()
        events_dto = result.get("events")
        assert len(events_dto) == 1
        assert events_dto[0].title == privateevent1.title
        assert events_dto[0].owner.fullname == user2.fullname


def test_case_3_ADMIN_1(app, request, user1, user2, adminrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = adminrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test ADMIN accessing view_event(): 
        result = view_event(privateevent1.id)
        assert (result.get("event").title == privateevent1.title and \
                result.get("event").description == privateevent1.description)

def test_case_3_ADMIN_2(app, request, user1, user2, adminrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = adminrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test ADMIN accessing edit_event(): 
        try:
            result = edit_event(privateevent1.id)
            assert is_response(result) or \
                   (result.get("event").title == privateevent1.title and \
                    result.get("event").description == privateevent1.description)
        except SecurityException:
            assert True

def test_case_3_ADMIN_3(app, request, user1, user2, adminrole,
                         premiumuserrole, privateevent1, category1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role.
        #           a person user2 with PREMIUMUSER role.
        #           a category category1
        #           a private event owned by user2, of category1
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = adminrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.categories.append(category1)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test ADMIN accessing view_category(): 
        result = view_category(category1.id)
        assert len(result.get("category").events) == 1 
        assert result.get("category").events[0].title == privateevent1.title 
        assert result.get("category").events[0].owner.fullname == user2.fullname


#Test Case	4	Read core info of private event created by someone else and not invited or participating
# def test_case_4_VISITOR
def test_case_4_VISITOR(app, request, user2, 
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # Test VISITOR accessing events(): 
        result = events()
        events_dto = result.get("events")
        assert len(events_dto) == 0 or \
               (len(events_dto) == 1 and \
                events_dto[0].title is RESTRICTED and \
                (events_dto[0].owner is RESTRICTED or \
                 (events_dto[0].owner.name is RESTRICTED and \
                  events_dto[0].owner.surname is RESTRICTED)))


def test_case_4_VISITOR_1(app, request, user2,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # Test VISITOR accessing view_event(): 
        try:
            result = view_event(privateevent1.id)
            assert is_response(result) or \
                   (result.get("event").title is RESTRICTED and \
                    result.get("event").description is RESTRICTED)
        except SecurityException:
            assert True

def test_case_4_VISITOR_2(app, request, user2,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with VISITOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # Test VISITOR accessing edit_event(): 
        try:
            result = edit_event(privateevent1.id)
            assert is_response(result) or \
                   (result.get("event").title is RESTRICTED and \
                    result.get("event").description is RESTRICTED)
        except SecurityException:
            assert True

def test_case_4_VISITOR_3(app, request, user2,
                         premiumuserrole, privateevent1, category1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a category category1
        #           a private event owned by user2, of category1
        user2.role = premiumuserrole
        db.session.add(user2)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.categories.append(category1)
        db.session.add(privateevent1)
        db.session.commit()
        # Test FREEUSER accessing view_category(): 
        result = view_category(category1.id)
        assert len(result.get("category").events) == 0 or \
               (len(result.get("category").events) == 1 and \
                result.get("category").events[0].title is RESTRICTED and \
                (result.get("category").events[0].owner is RESTRICTED or \
                    (result.get("category").events[0].owner.name is RESTRICTED and \
                    result.get("category").events[0].owner.surname is RESTRICTED)))

# def test_case_4_FREEUSER
def test_case_4_FREEUSER(app, request, user1, user2, freeuserrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = freeuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test FREEUSER accessing events(): 
        result = events()
        events_dto = result.get("events")
        assert len(events_dto) == 0 or \
               (len(events_dto) == 1 and \
                events_dto[0].title is RESTRICTED and \
                (events_dto[0].owner is RESTRICTED or \
                 (events_dto[0].owner.name is RESTRICTED and \
                  events_dto[0].owner.surname is RESTRICTED)))


def test_case_4_FREEUSER_1(app, request, user1, user2, freeuserrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = freeuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test FREEUSER accessing view_event(): 
        try:
            result = view_event(privateevent1.id)
            assert is_response(result) or \
                   (result.get("event").title is RESTRICTED and \
                    result.get("event").description is RESTRICTED)
        except SecurityException:
            assert True

def test_case_4_FREEUSER_2(app, request, user1, user2, freeuserrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = freeuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test FREEUSER accessing edit_event(): 
        try:
            result = edit_event(privateevent1.id)
            assert is_response(result) or \
                   (result.get("event").title is RESTRICTED and \
                    result.get("event").description is RESTRICTED)
        except SecurityException:
            assert True

def test_case_4_FREEUSER_3(app, request, user1, user2, freeuserrole,
                         premiumuserrole, privateevent1, category1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a category category1
        #           a private event owned by user2, of category1
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = freeuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.categories.append(category1)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test FREEUSER accessing view_category(): 
        result = view_category(category1.id)
        assert len(result.get("category").events) == 0 or \
               (len(result.get("category").events) == 1 and \
                result.get("category").events[0].title is RESTRICTED and \
                (result.get("category").events[0].owner is RESTRICTED or \
                    (result.get("category").events[0].owner.name is RESTRICTED and \
                    result.get("category").events[0].owner.surname is RESTRICTED)))


# def test_case_4_PREMIUMUSER
def test_case_4_PREMIUMUSER(app, request, user1, user2,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test PREMIUMUSER accessing events(): 
        result = events()
        events_dto = result.get("events")
        assert len(events_dto) == 0 or \
               (len(events_dto) == 1 and \
                events_dto[0].title is RESTRICTED and \
                (events_dto[0].owner is RESTRICTED or \
                 (events_dto[0].owner.name is RESTRICTED and \
                  events_dto[0].owner.surname is RESTRICTED)))


def test_case_4_PREMIUMUSER_1(app, request, user1, user2,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test PREMIUMUSER accessing view_event(): 
        try:
            result = view_event(privateevent1.id)
            assert is_response(result) or \
                   (result.get("event").title is RESTRICTED and \
                    result.get("event").description is RESTRICTED)
        except SecurityException:
            assert True

def test_case_4_PREMIUMUSER_2(app, request, user1, user2,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test PREMIUMUSER accessing edit_event(): 
        try:
            result = edit_event(privateevent1.id)
            assert is_response(result) or \
                   (result.get("event").title is RESTRICTED and \
                    result.get("event").description is RESTRICTED)
        except SecurityException:
            assert True

def test_case_4_PREMIUMUSER_3(app, request, user1, user2,
                         premiumuserrole, privateevent1, category1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a category category1
        #           a private event owned by user2, of category1
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.categories.append(category1)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test PREMIUMUSER accessing view_category(): 
        result = view_category(category1.id)
        assert len(result.get("category").events) == 0 or \
               (len(result.get("category").events) == 1 and \
                result.get("category").events[0].title is RESTRICTED and \
                (result.get("category").events[0].owner is RESTRICTED or \
                    (result.get("category").events[0].owner.name is RESTRICTED and \
                    result.get("category").events[0].owner.surname is RESTRICTED)))

# def test_case_4_MODERATOR
def test_case_4_MODERATOR(app, request, user1, user2, moderatorrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = moderatorrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test MODERATOR accessing events(): 
        result = events()
        events_dto = result.get("events")
        assert len(events_dto) == 0 or \
               (len(events_dto) == 1 and \
                events_dto[0].title is RESTRICTED and \
                (events_dto[0].owner is RESTRICTED or \
                 (events_dto[0].owner.name is RESTRICTED and \
                  events_dto[0].owner.surname is RESTRICTED)))


def test_case_4_MODERATOR_1(app, request, user1, user2, moderatorrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = moderatorrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test MODERATOR accessing view_event(): 
        try:
            result = view_event(privateevent1.id)
            assert is_response(result) or \
                   (result.get("event").title is RESTRICTED and \
                    result.get("event").description is RESTRICTED)
        except SecurityException:
            assert True

def test_case_4_MODERATOR_2(app, request, user1, user2, moderatorrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = moderatorrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test MODERATOR accessing edit_event(): 
        try:
            result = edit_event(privateevent1.id)
            assert is_response(result) or \
                   (result.get("event").title is RESTRICTED and \
                    result.get("event").description is RESTRICTED)
        except SecurityException:
            assert True

def test_case_4_MODERATOR_3(app, request, user1, user2, moderatorrole,
                         premiumuserrole, privateevent1, category1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a category category1
        #           a private event owned by user2, of category1
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = moderatorrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.categories.append(category1)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test MODERATOR accessing view_category(): 
        result = view_category(category1.id)
        assert len(result.get("category").events) == 0 or \
               (len(result.get("category").events) == 1 and \
                result.get("category").events[0].title is RESTRICTED and \
                (result.get("category").events[0].owner is RESTRICTED or \
                    (result.get("category").events[0].owner.name is RESTRICTED and \
                    result.get("category").events[0].owner.surname is RESTRICTED)))

# def test_case_4_ADMIN
def test_case_4_ADMIN(app, request, user1, user2, adminrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = adminrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test ADMIN accessing events(): 
        result = events()
        events_dto = result.get("events")
        assert len(events_dto) == 0 or \
               (len(events_dto) == 1 and \
                events_dto[0].title is RESTRICTED and \
                (events_dto[0].owner is RESTRICTED or \
                 (events_dto[0].owner.name is RESTRICTED and \
                  events_dto[0].owner.surname is RESTRICTED)))


def test_case_4_ADMIN_1(app, request, user1, user2, adminrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = adminrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test ADMIN accessing view_event(): 
        try:
            result = view_event(privateevent1.id)
            assert is_response(result) or \
                   (result.get("event").title is RESTRICTED and \
                    result.get("event").description is RESTRICTED)
        except SecurityException:
            assert True

def test_case_4_ADMIN_2(app, request, user1, user2, adminrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = adminrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test ADMIN accessing edit_event(): 
        try:
            result = edit_event(privateevent1.id)
            assert is_response(result) or \
                   (result.get("event").title is RESTRICTED and \
                    result.get("event").description is RESTRICTED)
        except SecurityException:
            assert True

def test_case_4_ADMIN_3(app, request, user1, user2, adminrole,
                         premiumuserrole, privateevent1, category1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role.
        #           a person user2 with PREMIUMUSER role.
        #           a category category1
        #           a private event owned by user2, of category1
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = adminrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.categories.append(category1)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        # Test ADMIN accessing view_category(): 
        result = view_category(category1.id)
        assert len(result.get("category").events) == 0 or \
               (len(result.get("category").events) == 1 and \
                result.get("category").events[0].title is RESTRICTED and \
                (result.get("category").events[0].owner is RESTRICTED or \
                    (result.get("category").events[0].owner.name is RESTRICTED and \
                    result.get("category").events[0].owner.surname is RESTRICTED)))

#Test Case	5	View sent invitations, own
# N/A as there is no functionality provided in Flask implementation.

#Test Case	6	View sent invitations, others
# N/A as there is no functionality provided in Flask implementation.

#Test Case	7	View received invitations
# def test_case_7_VISITOR: 
# N/A as visitors cannot receive invitations

# def test_case_7_FREEUSER
def test_case_7_FREEUSER(app, request, user1, user2, freeuserrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = freeuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test FREEUSER accessing profile(): 
        result = profile()
        user_dto = result.get("user")
        assert len(user_dto.invitations) == 1

# def test_case_7_PREMIUMUSER
def test_case_7_PREMIUMUSER(app, request, user1, user2,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = premiumuserrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test PREMIUMUSER accessing profile(): 
        result = profile()
        user_dto = result.get("user")
        assert len(user_dto.invitations) == 1

# def test_case_7_MODERATOR
def test_case_7_MODERATOR(app, request, user1, user2, moderatorrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = moderatorrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test MODERATOR accessing profile(): 
        result = profile()
        user_dto = result.get("user")
        assert len(user_dto.invitations) == 1

# def test_case_7_ADMIN
def test_case_7_ADMIN(app, request, user1, user2, adminrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a private event owned by user2
        #           user2 invites user1 to this private event
        user2.role = premiumuserrole
        db.session.add(user2)
        user1.role = adminrole
        db.session.add(user1)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        # Test ADMIN accessing profile(): 
        result = profile()
        user_dto = result.get("user")
        assert len(user_dto.invitations) == 1

#Test Case	8	View received invitations, others
# N/A as visitors and users cannot access profile() of others

#Test Case	9	Invite user to join own event
# def test_case_9_VISITOR:
# N/A as visitors cannot own event

# def test_case_9_FREEUSER
def test_case_9_FREEUSER(app, request, user1, user2, freeuserrole,
                         publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role
        #           a person user2 with FREEUSER role.
        #           a public event owned by user2
        user1.role = freeuserrole
        db.session.add(user1)
        user2.role = freeuserrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user2)
        send_invite(user1.id, publicevent1.id)
        assert len(publicevent1.invitations) == 1
        assert publicevent1.invitations[0].invitee.id == user1.id

# def test_case_9_PREMIUMUSER
def test_case_9_PREMIUMUSER(app, request, user1, user2, freeuserrole, premiumuserrole,
                         publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role
        #           a person user2 with PREMIUMUSER role.
        #           a public event owned by user2
        user1.role = freeuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user2)
        send_invite(user1.id, publicevent1.id)
        assert len(publicevent1.invitations) == 1
        assert publicevent1.invitations[0].invitee.id == user1.id

# def test_case_9_MODERATOR
def test_case_9_MODERATOR(app, request, user1, user2, freeuserrole, moderatorrole,
                         publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role
        #           a person user2 with MODERATOR role.
        #           a public event owned by user2
        user1.role = freeuserrole
        db.session.add(user1)
        user2.role = moderatorrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user2)
        send_invite(user1.id, publicevent1.id)
        assert len(publicevent1.invitations) == 1
        assert publicevent1.invitations[0].invitee.id == user1.id

# def test_case_9_ADMIN
def test_case_9_ADMIN(app, request, user1, user2, freeuserrole, adminrole,
                         publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role
        #           a person user2 with ADMIN role.
        #           a public event owned by user2
        user1.role = freeuserrole
        db.session.add(user1)
        user2.role = adminrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user2)
        send_invite(user1.id, publicevent1.id)
        assert len(publicevent1.invitations) == 1
        assert publicevent1.invitations[0].invitee.id == user1.id

#Test Case	10	Invite user to join someone else event not managed
# def test_case_10_VISITOR
def test_case_10_VISITOR(app, request, user2, user3, freeuserrole,
                         premiumuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a public event owned by user2
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        db.session.commit()
        try:
            send_invite(user3.id, publicevent1.id)
        except SecurityException:
            assert True
        finally:
            assert len(publicevent1.invitations) == 0

# def test_case_10_FREEUSER
def test_case_10_FREEUSER(app, request, user1, user2, user3, freeuserrole,
                         premiumuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a public event owned by user2
        user1.role = freeuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user1)
        try:
            send_invite(user3.id, publicevent1.id)
        except SecurityException:
            assert True
        finally:
            assert len(publicevent1.invitations) == 0

def test_case_10_FREEUSER_1(app, request, user1, user2, user3, freeuserrole,
                         premiumuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a public event owned by user2, attended by user1
        user1.role = freeuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        publicevent1.attendants.append(user1)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user1)
        try:
            send_invite(user3.id, publicevent1.id)
        except SecurityException:
            assert True
        finally:
            assert len(publicevent1.invitations) == 0

# def test_case_10_PREMIUMUSER
def test_case_10_PREMIUMUSER(app, request, user1, user2, user3, freeuserrole,
                         premiumuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a public event owned by user2
        user1.role = premiumuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user1)
        try:
            send_invite(user3.id, publicevent1.id)
        except SecurityException:
            assert True
        finally:
            assert len(publicevent1.invitations) == 0

def test_case_10_PREMIUMUSER_1(app, request, user1, user2, user3, freeuserrole,
                         premiumuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a public event owned by user2, attended by user1
        user1.role = premiumuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        publicevent1.attendants.append(user1)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user1)
        try:
            send_invite(user3.id, publicevent1.id)
        except SecurityException:
            assert True
        finally:
            assert len(publicevent1.invitations) == 0

# def test_case_10_MODERATOR
def test_case_10_MODERATOR(app, request, user1, user2, user3, freeuserrole, moderatorrole,
                         premiumuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a public event owned by user2
        user1.role = moderatorrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user1)
        try:
            send_invite(user3.id, publicevent1.id)
        except SecurityException:
            assert True
        finally:
            assert len(publicevent1.invitations) == 0

def test_case_10_MODERATOR_1(app, request, user1, user2, user3, freeuserrole, moderatorrole,
                         premiumuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a public event owned by user2, attended by user1
        user1.role = moderatorrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        publicevent1.attendants.append(user1)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user1)
        try:
            send_invite(user3.id, publicevent1.id)
        except SecurityException:
            assert True
        finally:
            assert len(publicevent1.invitations) == 0

# def test_case_10_ADMIN
def test_case_10_ADMIN(app, request, user1, user2, user3, freeuserrole, adminrole,
                         premiumuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a public event owned by user2
        user1.role = adminrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user1)
        try:
            send_invite(user3.id, publicevent1.id)
        except SecurityException:
            assert True
        finally:
            assert len(publicevent1.invitations) == 0

def test_case_10_ADMIN_1(app, request, user1, user2, user3, freeuserrole, adminrole,
                         premiumuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a public event owned by user2, attended by user1
        user1.role = adminrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        publicevent1.attendants.append(user1)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user1)
        try:
            send_invite(user3.id, publicevent1.id)
        except SecurityException:
            assert True
        finally:
            assert len(publicevent1.invitations) == 0

#Test Case	11	Invite user to join event managed
def test_case_11_FREEUSER(app, request, user1, user2, user3, freeuserrole,
                         premiumuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a public event owned by user2, managed by user1
        user1.role = freeuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        publicevent1.attendants.append(user1)
        publicevent1.managedBy.append(user1)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user1)
        send_invite(user3.id, publicevent1.id)
        assert len(publicevent1.invitations) == 1
        assert publicevent1.invitations[0].invitee.id == user3.id

def test_case_11_PREMIUMUSER(app, request, user1, user2, user3, freeuserrole,
                         premiumuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a public event owned by user2, managed by user1
        user1.role = premiumuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        publicevent1.attendants.append(user1)
        publicevent1.managedBy.append(user1)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user1)
        send_invite(user3.id, publicevent1.id)
        assert len(publicevent1.invitations) == 1
        assert publicevent1.invitations[0].invitee.id == user3.id

         
def test_case_11_MODERATOR(app, request, user1, user2, user3, freeuserrole, moderatorrole,
                         premiumuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a public event owned by user2, managed by user1
        user1.role = moderatorrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        publicevent1.attendants.append(user1)
        publicevent1.managedBy.append(user1)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user1)
        send_invite(user3.id, publicevent1.id)
        assert len(publicevent1.invitations) == 1
        assert publicevent1.invitations[0].invitee.id == user3.id

def test_case_11_ADMIN(app, request, user1, user2, user3, freeuserrole, adminrole,
                         premiumuserrole, publicevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a public event owned by user2, managed by user1
        user1.role = adminrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        publicevent1.attendants.append(user1)
        publicevent1.managedBy.append(user1)
        db.session.add(publicevent1)
        db.session.commit()
        # login
        login_user(user1)
        send_invite(user3.id, publicevent1.id)
        assert len(publicevent1.invitations) == 1
        assert publicevent1.invitations[0].invitee.id == user3.id

#Test Case	12	Cancel invitation to join own event
# N/A as no functionality provided

#Test Case	13	Cancel invitation by someone else
# N/A as no functionality provided

#Test Case	14	Cancel invitation to join event managed
# N/A as no functionality provided

#Test Case	15	Accept own invite
def test_case_15_FREEUSER(app, request, user1, user2, freeuserrole,
                         premiumuserrole, publicevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role
        #           a person user2 with PREMIUMUSER role.
        #           a public event owned by user2
        #           user2 invites user1 for attending this public event
        user1.role = freeuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        invite1.event = publicevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        accept_invitation(invite1.id)
        assert user1.id in [m.id for m in publicevent1.attendants]
        assert len(publicevent1.invitations) == 0

def test_case_15_PREMIUMUSER(app, request, user1, user2,
                         premiumuserrole, publicevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role
        #           a person user2 with PREMIUMUSER role.
        #           a public event owned by user2
        #           user2 invites user1 for attending this public event
        user1.role = premiumuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        invite1.event = publicevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        accept_invitation(invite1.id)
        assert user1.id in [m.id for m in publicevent1.attendants]
        assert len(publicevent1.invitations) == 0

def test_case_15_MODERATOR(app, request, user1, user2, moderatorrole,
                         premiumuserrole, publicevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role
        #           a person user2 with PREMIUMUSER role.
        #           a public event owned by user2
        #           user2 invites user1 for attending this public event
        user1.role = moderatorrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        invite1.event = publicevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        accept_invitation(invite1.id)
        assert user1.id in [m.id for m in publicevent1.attendants]
        assert len(publicevent1.invitations) == 0

def test_case_15_ADMIN(app, request, user1, user2, adminrole,
                         premiumuserrole, publicevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role
        #           a person user2 with PREMIUMUSER role.
        #           a public event owned by user2
        #           user2 invites user1 for attending this public event
        user1.role = adminrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        invite1.event = publicevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        accept_invitation(invite1.id)
        assert user1.id in [m.id for m in publicevent1.attendants]
        assert len(publicevent1.invitations) == 0

#Test Case	16	Accept invite to someone else
def test_case_16_VISITOR(app, request, user1, user2, freeuserrole,
                         premiumuserrole, publicevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role
        #           a person user2 with PREMIUMUSER role.
        #           a public event owned by user2
        #           user2 invites user1 for attending this public event
        user1.role = freeuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        invite1.event = publicevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        try:
            accept_invitation(invite1.id)
        except SecurityException:
            assert True
        finally:
            assert user1.id not in [m.id for m in publicevent1.attendants]
            assert len(publicevent1.invitations) == 1

def test_case_16_FREEUSER(app, request, user1, user2, user3, freeuserrole,
                         premiumuserrole, publicevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a public event owned by user2
        #           user2 invites user1 for attending this public event
        user1.role = freeuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        invite1.event = publicevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user3)
        try:
            accept_invitation(invite1.id)
        except SecurityException:
            assert True
        finally:
            assert user1.id not in [m.id for m in publicevent1.attendants]
            assert len(publicevent1.invitations) == 1

def test_case_16_PREMIUMUSER(app, request, user1, user2, user3,
                         premiumuserrole, publicevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1, user3 with PREMIUMUSER role
        #           a person user2 with PREMIUMUSER role.
        #           a public event owned by user2
        #           user2 invites user1 for attending this public event
        user1.role = premiumuserrole
        db.session.add(user1)
        user3.role = premiumuserrole
        db.session.add(user3)
        user2.role = premiumuserrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        invite1.event = publicevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user3)
        try:
            accept_invitation(invite1.id)
        except SecurityException:
            assert True
        finally:
            assert user1.id not in [m.id for m in publicevent1.attendants]
            assert len(publicevent1.invitations) == 1

def test_case_16_MODERATOR(app, request, user1, user2, user3, moderatorrole,
                         premiumuserrole, publicevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1, user3 with MODERATOR role
        #           a person user2 with PREMIUMUSER role.
        #           a public event owned by user2
        #           user2 invites user1 for attending this public event
        user1.role = moderatorrole
        db.session.add(user1)
        user3.role = moderatorrole
        db.session.add(user3)
        user2.role = premiumuserrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        invite1.event = publicevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user3)
        try:
            accept_invitation(invite1.id)
        except SecurityException:
            assert True
        finally:
            assert user1.id not in [m.id for m in publicevent1.attendants]
            assert len(publicevent1.invitations) == 1

def test_case_16_ADMIN(app, request, user1, user2, user3, adminrole,
                         premiumuserrole, publicevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1, user3 with ADMIN role
        #           a person user2 with PREMIUMUSER role.
        #           a public event owned by user2
        #           user2 invites user1 for attending this public event
        user1.role = adminrole
        db.session.add(user1)
        user3.role = adminrole
        db.session.add(user3)
        user2.role = premiumuserrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        invite1.event = publicevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user3)
        try:
            accept_invitation(invite1.id)
        except SecurityException:
            assert True
        finally:
            assert user1.id not in [m.id for m in publicevent1.attendants]
            assert len(publicevent1.invitations) == 1

#Test Case	17	Decline own invite
def test_case_17_FREEUSER(app, request, user1, user2, freeuserrole,
                         premiumuserrole, publicevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role
        #           a person user2 with PREMIUMUSER role.
        #           a public event owned by user2
        #           user2 invites user1 for attending this public event
        user1.role = freeuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        invite1.event = publicevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        decline_invitation(invite1.id)
        assert user1.id not in [m.id for m in publicevent1.attendants]
        assert len(publicevent1.invitations) == 0

def test_case_17_PREMIUMUSER(app, request, user1, user2,
                         premiumuserrole, publicevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role
        #           a person user2 with PREMIUMUSER role.
        #           a public event owned by user2
        #           user2 invites user1 for attending this public event
        user1.role = premiumuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        invite1.event = publicevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        decline_invitation(invite1.id)
        assert user1.id not in [m.id for m in publicevent1.attendants]
        assert len(publicevent1.invitations) == 0

def test_case_17_MODERATOR(app, request, user1, user2, moderatorrole,
                         premiumuserrole, publicevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role
        #           a person user2 with PREMIUMUSER role.
        #           a public event owned by user2
        #           user2 invites user1 for attending this public event
        user1.role = moderatorrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        invite1.event = publicevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        decline_invitation(invite1.id)
        assert user1.id not in [m.id for m in publicevent1.attendants]
        assert len(publicevent1.invitations) == 0

def test_case_17_ADMIN(app, request, user1, user2, adminrole,
                         premiumuserrole, publicevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role
        #           a person user2 with PREMIUMUSER role.
        #           a public event owned by user2
        #           user2 invites user1 for attending this public event
        user1.role = adminrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        publicevent1.owner = user2 
        publicevent1.attendants.append(user2)
        publicevent1.managedBy.append(user2)
        db.session.add(publicevent1)
        invite1.event = publicevent1
        invite1.invitedBy = user2
        invite1.invitee = user1
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user1)
        decline_invitation(invite1.id)
        assert user1.id not in [m.id for m in publicevent1.attendants]
        assert len(publicevent1.invitations) == 0

#Test Case	18	Change invitee in Invite
# N/A as no functionality provided

#Test Case	19	Change invitedBy in Invite
# N/A as no functionality provided

#Test Case	20	Change event in Invite
# N/A as no functionality provided

#Test Case	21	Invite user who already requested to join event, managed
def test_case_21_FREEUSER(app, request, user1, user2, user3, freeuserrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a private event owned by user2, managed by user1 
        #           (this should be okay since user1 can be invited then promoted)
        #           user3 requested to join the event
        user1.role = freeuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.attendants.append(user1)
        privateevent1.managedBy.append(user1)
        privateevent1.requesters.append(user3)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        try:
            send_invite(user3.id, privateevent1.id)
        except SecurityException:
            assert True
        finally:
            assert user3.id in [m.id for m in privateevent1.requesters]
            assert len(privateevent1.invitations) == 0
        

def test_case_21_PREMIUMUSER(app, request, user1, user2, user3, freeuserrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a private event owned by user2, managed by user1 
        #           (this should be okay since user1 can be invited then promoted)
        #           user3 requested to join the event
        user1.role = premiumuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.attendants.append(user1)
        privateevent1.managedBy.append(user1)
        privateevent1.requesters.append(user3)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        try:
            send_invite(user3.id, privateevent1.id)
        except SecurityException:
            assert True
        finally:
            assert user3.id in [m.id for m in privateevent1.requesters]
            assert len(privateevent1.invitations) == 0

def test_case_21_MODERATOR(app, request, user1, user2, user3, freeuserrole, moderatorrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a private event owned by user2, managed by user1 
        #           (this should be okay since user1 can be invited then promoted)
        #           user3 requested to join the event
        user1.role = moderatorrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.attendants.append(user1)
        privateevent1.managedBy.append(user1)
        privateevent1.requesters.append(user3)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        try:
            send_invite(user3.id, privateevent1.id)
        except SecurityException:
            assert True
        finally:
            assert user3.id in [m.id for m in privateevent1.requesters]
            assert len(privateevent1.invitations) == 0

def test_case_21_ADMIN(app, request, user1, user2, user3, freeuserrole, adminrole,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role.
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a private event owned by user2, managed by user1 
        #           (this should be okay since user1 can be invited then promoted)
        #           user3 requested to join the event
        user1.role = adminrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.attendants.append(user1)
        privateevent1.managedBy.append(user1)
        privateevent1.requesters.append(user3)
        db.session.add(privateevent1)
        db.session.commit()
        # login
        login_user(user1)
        try:
            send_invite(user3.id, privateevent1.id)
        except SecurityException:
            assert True
        finally:
            assert user3.id in [m.id for m in privateevent1.requesters]
            assert len(privateevent1.invitations) == 0

#Test Case	22	Request to join already invited
def test_case_22_FREEUSER(app, request, user1, user2, user3, freeuserrole,
                         premiumuserrole, privateevent1, invite1):
    with current_app.test_request_context():
        # Scenario: a person user1 with FREEUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with FREEUSER role.
        #           a private event owned by user2, managed by user1 
        #           (this should be okay since user1 can be invited then promoted)
        #           user3 invited by user1
        user1.role = freeuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = freeuserrole
        db.session.add(user3)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.attendants.append(user1)
        privateevent1.managedBy.append(user1)
        privateevent1.requesters.append(user3)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user1
        invite1.invitee = user3
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user3)
        try:
            join(privateevent1.id)
        except SecurityException:
            assert True
        finally:
            assert user3.id not in [m.id for m in privateevent1.requesters]
            assert len(privateevent1.invitations) == 1
        

def test_case_22_PREMIUMUSER(app, request, user1, user2, user3, freeuserrole, invite1,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with PREMIUMUSER role.
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with PREMIUMUSER role.
        #           a private event owned by user2, managed by user1 
        #           (this should be okay since user1 can be invited then promoted)
        #           user3 invited by user1
        user1.role = premiumuserrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = premiumuserrole
        db.session.add(user3)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.attendants.append(user1)
        privateevent1.managedBy.append(user1)
        privateevent1.requesters.append(user3)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user1
        invite1.invitee = user3
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user3)
        try:
            join(privateevent1.id)
        except SecurityException:
            assert True
        finally:
            assert user3.id not in [m.id for m in privateevent1.requesters]
            assert len(privateevent1.invitations) == 1

def test_case_22_MODERATOR(app, request, user1, user2, user3, freeuserrole, moderatorrole, invite1,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with MODERATOR role.
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with MODERATOR role.
        #           a private event owned by user2, managed by user1 
        #           (this should be okay since user1 can be invited then promoted)
        #           user3 invited by user1
        user1.role = moderatorrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = moderatorrole
        db.session.add(user3)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.attendants.append(user1)
        privateevent1.managedBy.append(user1)
        privateevent1.requesters.append(user3)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user1
        invite1.invitee = user3
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user3)
        try:
            join(privateevent1.id)
        except SecurityException:
            assert True
        finally:
            assert user3.id not in [m.id for m in privateevent1.requesters]
            assert len(privateevent1.invitations) == 1

def test_case_22_ADMIN(app, request, user1, user2, user3, freeuserrole, adminrole, invite1,
                         premiumuserrole, privateevent1):
    with current_app.test_request_context():
        # Scenario: a person user1 with ADMIN role.
        #           a person user2 with PREMIUMUSER role.
        #           a person user3 with ADMIN role.
        #           a private event owned by user2, managed by user1 
        #           (this should be okay since user1 can be invited then promoted)
        #           user3 invited by user1
        user1.role = adminrole
        db.session.add(user1)
        user2.role = premiumuserrole
        db.session.add(user2)
        user3.role = adminrole
        db.session.add(user3)
        privateevent1.owner = user2 
        privateevent1.attendants.append(user2)
        privateevent1.managedBy.append(user2)
        privateevent1.attendants.append(user1)
        privateevent1.managedBy.append(user1)
        privateevent1.requesters.append(user3)
        db.session.add(privateevent1)
        invite1.event = privateevent1
        invite1.invitedBy = user1
        invite1.invitee = user3
        db.session.add(invite1)
        db.session.commit()
        # login
        login_user(user3)
        try:
            join(privateevent1.id)
        except SecurityException:
            assert True
        finally:
            assert user3.id not in [m.id for m in privateevent1.requesters]
            assert len(privateevent1.invitations) == 1
