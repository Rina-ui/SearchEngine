from dotenv import load_dotenv
import os
from exa_py import Exa

exa = Exa("661e21ac-514e-4e8c-8434-de4ad51a0beb")

query = input("Search here: ")

response = exa.search(
    query,
    num_results=10,
    type='keyword',
    include_domains=['https://www.tiktok.com'],
    )

for result in response.results:
  print(f'Title: {result.title}')
  print(f'URL: {result.url}')
  print()