import { useState } from "react";
import { Button, Card, TickCard } from "@/components";
import { formatKcalDelta, formatNumber } from "@/lib/utils";

/** Nguyên liệu Việt mẫu — chỉ để dựng layout, dữ liệu thật lấy từ API sau. */
const DEMO_INGREDIENTS = [
  { id: "nuoc-mam", label: "Nước mắm", meta: "50 kcal/100g", group: "Gia vị & nước chấm" },
  { id: "mam-tom", label: "Mắm tôm", meta: "80 kcal/100g", group: "Gia vị & nước chấm" },
  { id: "hanh-tim", label: "Hành tím", meta: "72 kcal/100g", group: "Gia vị tươi" },
  { id: "sa", label: "Sả", meta: "99 kcal/100g", group: "Gia vị tươi" },
  { id: "rieng", label: "Riềng", meta: "71 kcal/100g", group: "Gia vị tươi" },
  { id: "ot", label: "Ớt tươi", meta: "40 kcal/100g", group: "Gia vị tươi" },
  { id: "rau-muong", label: "Rau muống", meta: "19 kcal/100g", group: "Rau củ" },
  { id: "ca-chua", label: "Cà chua", meta: "18 kcal/100g", group: "Rau củ" },
  { id: "thit-ba-chi", label: "Thịt ba chỉ", meta: "518 kcal/100g", group: "Thịt & hải sản" },
  { id: "ca-loc", label: "Cá lóc", meta: "97 kcal/100g", group: "Thịt & hải sản" },
  { id: "tom", label: "Tôm sú", meta: "99 kcal/100g", group: "Thịt & hải sản" },
  { id: "trung-ga", label: "Trứng gà", meta: "155 kcal/100g", group: "Thịt & hải sản" },
];

const GROUPS = ["Gia vị & nước chấm", "Gia vị tươi", "Rau củ", "Thịt & hải sản"];

export function DemoPage() {
  const [checked, setChecked] = useState<Set<string>>(new Set(["nuoc-mam", "hanh-tim", "ca-loc"]));

  const toggle = (id: string) =>
    setChecked((prev) => {
      const next = new Set(prev);
      if (next.has(id)) {
        next.delete(id);
      } else {
        next.add(id);
      }
      return next;
    });

  const target = 2100;
  const consumed = 1780;
  const remaining = target - consumed;

  return (
    <main className="mx-auto max-w-container px-5 py-16 md:py-24">
      <header className="max-w-prose">
        <p className="text-overline uppercase text-text-tertiary">Trang demo · Design system</p>
        <h1 className="mt-3 text-display text-text-primary">
          Nguyên liệu trong bếp,
          <br />
          gợi ý món ăn ngay.
        </h1>
        <p className="mt-4 text-body text-text-secondary">
          Tick nhanh những nguyên liệu bạn đang có — NutriMatch tìm công thức Việt phù hợp và tự
          tính calo vào ngân sách trong ngày của bạn.
        </p>
        <div className="mt-6 flex flex-wrap gap-3">
          <Button size="lg">Xem gợi ý món</Button>
          <Button size="lg" variant="secondary">
            Cập nhật cân nặng →
          </Button>
        </div>
      </header>

      {/* Khối số liệu TDEE */}
      <section className="mt-16 grid gap-3 sm:grid-cols-3">
        <Card>
          <p className="text-overline uppercase text-text-tertiary">Mục tiêu hôm nay</p>
          <p className="tabnum mt-2 text-h1 text-text-primary">{formatNumber(target)} kcal</p>
        </Card>
        <Card>
          <p className="text-overline uppercase text-text-tertiary">Đã nạp</p>
          <p className="tabnum mt-2 text-h1 text-text-primary">{formatNumber(consumed)} kcal</p>
        </Card>
        <Card>
          <p className="text-overline uppercase text-text-tertiary">Còn lại</p>
          <p className="tabnum mt-2 text-h1 text-success">{formatKcalDelta(remaining)}</p>
          <p className="mt-1 text-label text-text-tertiary">Đang thâm hụt — đúng lộ trình giảm cân</p>
        </Card>
      </section>

      {/* Kho nguyên liệu dạng tick */}
      <section className="mt-16">
        <div className="flex items-end justify-between gap-4">
          <div>
            <h2 className="text-h2 text-text-primary">Kho nguyên liệu</h2>
            <p className="mt-1 text-body text-text-secondary">
              Đã chọn {checked.size} nguyên liệu → 8 món nấu được
            </p>
          </div>
          <Button variant="ghost">Xoá hết</Button>
        </div>

        <div className="mt-6 space-y-8">
          {GROUPS.map((group) => (
            <div key={group}>
              <h3 className="sticky top-0 z-10 bg-bg-base py-2 text-label text-text-tertiary">
                {group}
              </h3>
              <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-4">
                {DEMO_INGREDIENTS.filter((i) => i.group === group).map((i) => (
                  <TickCard
                    key={i.id}
                    label={i.label}
                    meta={i.meta}
                    checked={checked.has(i.id)}
                    onToggle={() => toggle(i.id)}
                  />
                ))}
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Card công thức mẫu */}
      <section className="mt-16">
        <h2 className="text-h2 text-text-primary">Gợi ý cho bạn</h2>
        <div className="mt-6 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
          <Card
            title="Canh chua cá lóc"
            description="Món miền Nam · 35 phút · 240 kcal/phần"
          >
            <span className="inline-flex rounded-pill bg-bg-inset px-2.5 py-1 text-label text-text-tertiary">
              Khớp 4/6 nguyên liệu · thiếu me, bạc hà
            </span>
          </Card>
          <Card title="Thịt ba chỉ kho tiêu" description="Món kho · 45 phút · 520 kcal/phần">
            <span className="inline-flex rounded-pill bg-bg-inset px-2.5 py-1 text-label text-text-tertiary">
              Khớp 5/5 nguyên liệu · đủ đồ
            </span>
          </Card>
          <Card title="Rau muống xào tỏi" description="Món xào · 10 phút · 90 kcal/phần">
            <span className="inline-flex rounded-pill bg-bg-inset px-2.5 py-1 text-label text-text-tertiary">
              Khớp 2/3 nguyên liệu · thiếu tỏi
            </span>
          </Card>
        </div>
      </section>
    </main>
  );
}
