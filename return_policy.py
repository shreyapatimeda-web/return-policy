def check_return_eligibility(
    customer_name, product_name, days_since_delivery
):
  if days_since_delivery < 0:
    raise ValueError("Days since delivery cannot be negative.")
  if days_since_delivery <= 7:
    status = "Eligible for Return"
  else:
    status = "Not Eligible for Return"
  return {
      "customer": customer_name,
      "product": product_name,
      "days": days_since_delivery,
      "status": status,
  }


if __name__ == "__main__":
  res = check_return_eligibility("Aarav", "Wireless Mouse", 5)
  print(
      f"Customer: {res['customer']} | Product: {res['product']} | Days:"
      f" {res['days']} | Status: {res['status']}"
  )