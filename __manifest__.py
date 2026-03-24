# -*- coding: utf-8 -*-
{
    'name': 'Social TikTok',
    'version': '19.0.1.0.0',
    'category': 'Marketing/Social Marketing',
    'author': "Centrics Business Solutions (Pvt) Ltd",
    'license': 'OPL-1',
    'website': 'http://www.centrics.cloud/',
    'summary': 'Connect TikTok accounts to Social Marketing and schedule video posts',
    'description': """
    1. Connect one or more TikTok accounts via OAuth 2.0 (authorization code flow)
    2. Publish video posts to TikTok directly from the Social Marketing composer
    3. Set per-post privacy level: Public, Friends, Followers, or Private
    4. Pull the account's latest videos into the Social Marketing feed stream
    5. Display engagement stats on each stream card: likes, comments, shares and views
    6. Sync follower count and total likes to the Social Accounts dashboard
    7. Store TikTok App credentials (Client Key and Client Secret) in Settings
    8. Auto-create a User Videos stream when a TikTok account is first linked
    """,
    'depends': ['social'],
    'data': [
        'data/social_media_data.xml',
        'views/social_tiktok_templates.xml',
        'views/social_post_template_views.xml',
        'views/social_stream_post_views.xml',
        'views/res_config_settings_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'assets': {
        'web.assets_backend': [
            'social_tiktok/static/src/js/stream_post_kanban_record.js',
            'social_tiktok/static/src/scss/social_tiktok.scss',
            'social_tiktok/static/src/xml/**/*',
        ],
    },
}
