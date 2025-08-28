from django.core.management.base import BaseCommand
from django.utils.text import slugify
from news.models import Category, News
from django.utils import timezone
import random

class Command(BaseCommand):
    help = 'Creates sample categories and news articles for testing'

    def handle(self, *args, **kwargs):
        # Create categories
        categories = [
            {'name': 'Politics', 'slug': 'politics'},
            {'name': 'Sports', 'slug': 'sports'},
            {'name': 'Entertainment', 'slug': 'entertainment'},
            {'name': 'Technology', 'slug': 'technology'},
            {'name': 'Business', 'slug': 'business'},
            {'name': 'Health', 'slug': 'health'},
        ]

        for cat_data in categories:
            category, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults={'name': cat_data['name']}
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created category: {category.name}'))
            else:
                self.stdout.write(f'Category already exists: {category.name}')

        # Sample authors
        authors = ['John Smith', 'Jane Doe', 'Michael Johnson', 'Sarah Williams', 'Robert Brown']

        # Sample news titles and content
        news_samples = [
            {
                'category': 'politics',
                'titles': [
                    'New Policy Announced for Economic Growth',
                    'Government Unveils Infrastructure Plan',
                    'Election Results: What They Mean for the Country',
                    'International Relations Strengthen with New Treaty',
                    'Parliament Debates New Tax Reforms'
                ],
                'content': 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl.'
            },
            {
                'category': 'sports',
                'titles': [
                    'Local Team Wins Championship',
                    'Athlete Breaks World Record',
                    'Major Tournament Begins This Weekend',
                    'Coach Announces Retirement After 20 Years',
                    'New Stadium Construction Approved'
                ],
                'content': 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl.'
            },
            {
                'category': 'entertainment',
                'titles': [
                    'New Movie Breaks Box Office Records',
                    'Celebrity Announces World Tour',
                    'Award Show Highlights and Winners',
                    'Streaming Service Launches Original Series',
                    'Music Festival Lineup Revealed'
                ],
                'content': 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl.'
            },
            {
                'category': 'technology',
                'titles': [
                    'New Smartphone Features Revolutionary Technology',
                    'Tech Company Announces AI Breakthrough',
                    'Cybersecurity Concerns Rise with New Threat',
                    'Electric Vehicle Sales Reach Record High',
                    'Social Media Platform Introduces New Features'
                ],
                'content': 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl.'
            },
            {
                'category': 'business',
                'titles': [
                    'Stock Market Reaches All-Time High',
                    'Major Merger Creates Industry Giant',
                    'Startup Secures Record Funding Round',
                    'Retail Chain Announces Expansion Plans',
                    'Economic Forecast Predicts Growth'
                ],
                'content': 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl.'
            },
            {
                'category': 'health',
                'titles': [
                    'New Medical Breakthrough Offers Hope',
                    'Health Officials Issue Seasonal Advisory',
                    'Study Reveals Benefits of Mediterranean Diet',
                    'Mental Health Awareness Campaign Launches',
                    'Fitness Trend Gains Popularity Nationwide'
                ],
                'content': 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl. Nullam auctor, nisl eget ultricies tincidunt, nisl nisl aliquam nisl, eget aliquam nisl nisl eget nisl.'
            },
        ]

        # Create news articles
        created_count = 0
        for sample in news_samples:
            category = Category.objects.get(slug=sample['category'])
            for title in sample['titles']:
                # Check if article with this title already exists
                if not News.objects.filter(title=title).exists():
                    # Create article
                    article = News.objects.create(
                        title=title,
                        author=random.choice(authors),
                        category=category,
                        content=sample['content'],
                        created_at=timezone.now() - timezone.timedelta(days=random.randint(0, 30)),
                        is_featured=random.choice([True, False, False, False])  # 25% chance of being featured
                    )
                    created_count += 1

        self.stdout.write(self.style.SUCCESS(f'Successfully created {created_count} news articles'))