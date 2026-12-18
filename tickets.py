def close(ticket):
    """Cerrar un ticket es idempotente."""
    # Cerrar varias veces un ticket no debe volver a abrirlo.
    ticket['closed'] = True
    return ticket
