from os import environ
import dj_database_url

DATABASES = {
    'default': dj_database_url.config(default='sqlite:///db.sqlite3')
}

# Allow Heroku to serve your app
ALLOWED_HOSTS = ['charity-lab-9f7c7b493bc8.herokuapp.com']

DEBUG = False

OTREE_DEFAULT_SESSION = 'main_experiment'
OTREE_AUTH_LEVEL = 'STUDY'


SESSION_CONFIGS = [
    {
        'name': 'main_experiment',
        'display_name': 'Study',
        'num_demo_participants': 1,  # Set this to the desired number of participants
        'app_sequence': ['disclaimer_consent', 'task_instructions', 'task', 'bonus_app'],
        'university': 'lmu_muenchen', # uni_wien, wu_wien, hu_berlin or lmu_muenchen (hu_berlin and lmu_muenchen use the same payment-survey flow as wu_wien)
        # Base URL of the WU payment survey app (used to verify that non-donors submitted their payment data)
        'payment_survey_url': 'https://wu-payment-survey-239a632bf340.herokuapp.com',
    },
]

ROOMS = [
    dict( name = 'Study', display_name = 'Study'),
    dict(name='VCEEroom', display_name='VCEE Room'),
]

INSTALLED_APPS = [
    'otree',
    'disclaimer_consent',
    'task_instructions',
    'task',
    'bonus_app',
]

# if you set a property in SESSION_CONFIG_DEFAULTS, it will be inherited by all configs
# in SESSION_CONFIGS, except those that explicitly override it.
# the session config can be accessed from methods in your apps as self.session.config,
# e.g. self.session.config['participation_fee']

SESSION_CONFIG_DEFAULTS = dict(
    real_world_currency_per_point=1.00, participation_fee=5.00, doc=""
)

PARTICIPANT_FIELDS = [
    'expiry',
    'difficulty_order',
    'final_round_correctness',
    'final_round_correctness_task2',
    'gender',  # copied from the demographics page; used as stratum for treatment assignment
    'level_1_treatment',  # Anonymity or Observability (assigned to donors after the donation decision)
    'level_2_treatment',  # Moral message or No message (assigned to donors after the donation decision)
    'level_3_treatment',  # No freeze or Freeze (feature disabled: always 'No freeze')
    'difficulty_level', # stores difficulty level that is played first
]
SESSION_FIELDS = [
    'deduction_treatment_blocks',  # per-gender permuted blocks for sequential treatment assignment of donors
]

# ISO-639 code
# for example: de, fr, ja, ko, zh-hans
LANGUAGE_CODE = 'en'

# e.g. EUR, GBP, CNY, JPY
REAL_WORLD_CURRENCY_CODE = 'EUR'
USE_POINTS = True

ADMIN_USERNAME = 'admin'
# for security, best to set admin password in an environment variable
ADMIN_PASSWORD = 'ADMIN_PASSWORD_MARGUN'

DEMO_PAGE_INTRO_HTML = ""

SECRET_KEY = 'SECRET_KEY_MARGUN'

