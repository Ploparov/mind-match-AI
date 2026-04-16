import { motion } from "framer-motion";

const stats = [
  { value: "10", label: "คำถามเพื่อค้นหา Culture Fit ของคุณ" },
  { value: "3", label: "บริษัทที่ตรงกับทัศนคติคุณที่สุด" },
  { value: "100%", label: "ประมวลผลด้วย AI ที่เข้าใจภาษาไทย" },
];

export const Stats = () => {
  return (
    <section className="py-20 border-y border-gray-800/50 bg-navy/50">
      <div className="container mx-auto px-6">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-12 text-center">
          {stats.map((stat, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ delay: i * 0.1 }}
              viewport={{ once: true }}
              className="space-y-2"
            >
              <div className="text-5xl lg:text-6xl font-bold bg-gradient-to-r from-aiorme-red to-aiorme-orange bg-clip-text text-transparent">
                {stat.value}
              </div>
              <div className="text-gray-400 font-medium">
                {stat.label}
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
};
