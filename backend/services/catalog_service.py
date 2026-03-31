from backend.schemas.order import CatalogItemRead, PackageRead


def get_catalog_items() -> list[CatalogItemRead]:
    """Static catalog that can later be moved to database/admin panel."""
    return [
        CatalogItemRead(
            key="pubg",
            title="PUBG Mobile",
            subtitle="UC top-up",
            accent="#0f766e",
            packages=[
                PackageRead(label="60 UC", amount=60, price=11000),
                PackageRead(label="325 UC", amount=325, price=52000),
                PackageRead(label="660 UC", amount=660, price=99000),
            ],
        ),
        CatalogItemRead(
            key="mlbb",
            title="Mobile Legends",
            subtitle="Diamond top-up",
            accent="#1d4ed8",
            packages=[
                PackageRead(label="86 Diamond", amount=86, price=16000),
                PackageRead(label="172 Diamond", amount=172, price=31000),
                PackageRead(label="706 Diamond", amount=706, price=118000),
            ],
        ),
        CatalogItemRead(
            key="freefire",
            title="Free Fire",
            subtitle="Diamond top-up",
            accent="#ea580c",
            packages=[
                PackageRead(label="100 Diamond", amount=100, price=12000),
                PackageRead(label="310 Diamond", amount=310, price=33000),
                PackageRead(label="1060 Diamond", amount=1060, price=109000),
            ],
        ),
    ]
