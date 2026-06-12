import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def get_discount_rate(tier: str, quantity: int) -> float:
    """Trả về tỷ lệ chiết khấu dựa trên hạng thành viên và số lượng."""

    logger.debug(f"Đang tính toán chiết khấu cho hạng {tier} với số lượng {quantity}")
# Vì chứa dòng level=logging.INFO, # CHÚ Ý: Mức độ log hiện tại của hệ thống
# Ngay từ đầu đã thiết lập mức INFO > DEBUG => Nên chỉ hiển thị các mức độ trên INFO(WARNING<ERROR<CRITICAL)

    if quantity <= 0:
        raise ValueError("Quantity must be positive")

    if tier == "silver":
        rate = 0.05
    elif tier == "gold":
        rate = 0.10
    elif tier == "diamond":
        rate = 0.15
    else:
        rate = 0.0


    if quantity >= 50:
        rate += 0.05

    logger.debug(f"Tỷ lệ chiết khấu cuối cùng: {rate}")

    return rate


def calculate_agency_total(price: float,quantity: int,tier: str) -> float:
    """Tính tổng tiền sau chiết khấu."""

    if price < 0:
        raise ValueError("Đơn giá không được âm")

    rate = get_discount_rate(tier, quantity)

    final_price = price * quantity * (1 - rate)

    logger.info(f"Kết quả: Tổng tiền = {final_price}")

    return final_price


if __name__ == "__main__":
    calculate_agency_total(100, 50, "gold")
    calculate_agency_total(100, -5, "silver")

    
