from backend.ingestion import ingest_meeting


meetings = [

"""
Noah: Cloud migration expenses are increasing.

Olivia: Kubernetes maintenance costs remain unresolved.

Emma: We may need to postpone scaling plans.
""",

"""
James: Deployment delays continue affecting release schedules.

Sophia: Infrastructure budgeting remains unclear.

Liam: We should investigate cheaper orchestration solutions.
""",

"""
Ava: Marketing campaign performance improved this quarter.

Mason: Social engagement metrics are increasing.

Lucas: We should expand ad targeting.
"""
]


for transcript in meetings:

    analysis = ingest_meeting(transcript)

    print(analysis)
    print("-" * 50)