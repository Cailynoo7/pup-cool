# A — 导入封装轮廓样式试验未生效

精确基线、可复用铜线和编译后几何在 baseline 中；SW1 使用 jlcpcb:C79167。trial-unapplied.patch 只为 SW1 增加三个 visibility: hidden 通用选择器，不改变位置、引脚或网络。补丁未应用到当前项目。

复现步骤（只在独立项目副本中）：
1. 保留 baseline/source 原样，先运行 preview，抽取 SW1 的 pcb_component_id 所属 pcb_silkscreen_* 记录。
2. 在副本应用补丁，再运行同样的 preview；按组件归属、图形类型、route 和 stroke_width 比较，忽略易变的记录 ID。
3. 记录样式是否报不支持、路径是否消失，以及新运行 ID。不要在主项目运行布线或修改生成的原生板。

编译复跑需要完整项目副本、相同的运行环境，以及可用的原供应商封装或其原始缓存。本包提供准确源上下文和现存证据，不承诺在缺少这些输入时独立离线编译；verify.py 不会尝试编译或补齐外部资产。

历史观测：preview 接受了声明，6 段 pcb_silkscreen_path 均保留，坐标与线宽未变。历史 after 编译几何未留存，因此这部分不是可独立核验的完整前后对照；本包保留历史记录、原始 preview 返回及当前恢复后基线。

API 证据只说明 silkscreenTextVisibility 控制文字，枚举的 PcbSx 选择器针对文字。Record<string, ...> 允许传入字符串，并不保证轮廓选择器受到实现支持。应向支持人员询问受支持的轮廓裁剪入口，不将本试验直接宣称为已确认软件缺陷。相关公开 API 链接在 observation.json；为此前查阅证据，本轮未重新抓取上游文件。
