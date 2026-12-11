"""Three small, authored examples used by the demo and unit tests."""

EXAMPLES = [
    {
        "name": "supported",
        "reference": "Orders ship within five business days.",
        "answer": "Orders ship within five business days.",
        "expected": ["supported"],
    },
    {
        "name": "unsupported",
        "reference": "Orders ship within five business days.",
        "answer": "We provide free overnight shipping.",
        "expected": ["unsupported"],
    },
    {
        "name": "in between",
        "reference": "Refunds are available within 14 days for unopened items.",
        "answer": "A refund may be available for items returned within 20 days.",
        "expected": ["unclear"],
    },
]
