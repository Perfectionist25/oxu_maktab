import { useEffect, useState } from "react";
import { useLanguage } from "../../context/LanguageContext";

const sizeMap = {
  xs: "h-12 w-12 sm:h-14 sm:w-14",
  sm: "h-16 w-16 sm:h-20 sm:w-20",
  md: "h-20 w-20 sm:h-24 sm:w-24",
  lg: "h-24 w-24 sm:h-28 sm:w-28",
};

// CSS-анимация для перекатывания логотипа справа налево за текстом
const logoAnimationStyles = `
  @keyframes rollBehind {
    0% {
      transform: translateX(0) rotate(0deg);
      order: 2;
    }
    40% {
      transform: translateX(calc(-100% - 0.75rem)) rotate(360deg);
    }
    100% {
      transform: translateX(calc(-100% - 0.75rem)) rotate(720deg);
      order: -1;
    }
  }

  .logo-roll-animate {
    animation: rollBehind 0.9s cubic-bezier(0.25, 0.46, 0.45, 0.94) forwards;
  }
`;

export default function SchoolLogo({
  compact = false,
  light = false,
  size = "md",
  animateNav = false,
  logoSrc = "/logo_circle_centered_v4.png",
}) {
  const { pick } = useLanguage();
  const logoSize = sizeMap[size] || sizeMap.md;
  const [shouldAnimate, setShouldAnimate] = useState(false);

  // Запускаем анимацию только один раз при монтировании (при рефреше)
  useEffect(() => {
    if (animateNav) {
      // Небольшая задержка, чтобы DOM успел отрисоваться
      const timer = setTimeout(() => setShouldAnimate(true), 50);
      return () => clearTimeout(timer);
    }
  }, [animateNav]);

  const textBlock = (
    <div className="flex flex-col gap-0">
      <p
        className={`font-display text-xl font-semibold tracking-wide sm:text-2xl ${
          light ? "text-white" : "text-brand-primary"
        }`}
      >
        OSIYO
      </p>
      <p
        className={`-mt-1 text-[10px] font-semibold uppercase tracking-[0.18em] sm:text-[11px] sm:tracking-[0.22em] ${
          light ? "text-white/60" : "text-brand-secondary/70"
        }`}
      >
        {pick({
          uz: "Xalqaro maktabi",
          en: "International School",
          ru: "Международная школа",
        })}
      </p>
    </div>
  );

  const logoImg = (
    <img
      src={logoSrc}
      alt={pick({
        uz: "OSIYO XALQARO MAKTABI logotipi",
        en: "OSIYO INTERNATIONAL SCHOOL logo",
        ru: "Логотип школы OSIYO",
      })}
      className="h-full w-full scale-[1.12] object-contain object-center"
    />
  );

  // --- Режим без анимации (как было раньше) ---
  if (!animateNav) {
    return (
      <div className="flex items-center gap-3 sm:gap-4">
        {!compact && textBlock}
        <div className={`relative ${logoSize} shrink-0`}>{logoImg}</div>
      </div>
    );
  }

  // --- Анимированный режим (для Header) ---
  return (
    <>
      <style>{logoAnimationStyles}</style>
      <div className="relative flex items-center gap-3 sm:gap-4 overflow-visible">
        {/* Текст – всегда поверх логотипа (z-index выше) */}
        <div className="relative z-10">{textBlock}</div>

        {/* Логотип: изначально справа, затем анимируется и остаётся слева */}
        <div
          className={`${logoSize} shrink-0 ${
            shouldAnimate ? "logo-roll-animate" : ""
          }`}
          style={{ order: shouldAnimate ? undefined : 2 }}
        >
          {logoImg}
        </div>
      </div>
    </>
  );
}