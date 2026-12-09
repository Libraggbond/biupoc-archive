---
title: 金华迪加 ajax_act_set_bgmusic.php SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: ''
product: 金华迪加
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nKUMaIUU_SXD18sadCAhAx9VoulDU7kFAoRFuuNkFIW16ui9cLIr3knWiUtcjQGjROqctyZsFgdObOeP_tupkLc08LiF-4b3mD0Ha35sbKpU
references:
- https://cn-sec.com/archives/3934646.html
- https://cn-sec.com/archives/3933087.html
- https://cn-sec.com/archives/4115868.html
- https://www.ddpoc.com/DVB-2025-9019.html
- https://ddpoc.com/DVB-2025-9045.html
- https://cn-sec.com/archives/tag/%E9%87%91%E5%8D%8E%E8%BF%AA%E5%8A%A0%E7%8E%B0%E5%9C%BA%E5%A4%A7%E5%B1%8F%E4%BA%92%E5%8A%A8%E7%B3%BB%E7%BB%9F
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 金华迪加 ajax_act_set_bgmusic.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nKUMaIUU_SXD18sadCAhAx9VoulDU7kFAoRFuuNkFIW16ui9cLIr3knWiUtcjQGjROqctyZsFgdObOeP_tupkLc08LiF-4b3mD0Ha35sbKpU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：金华迪加
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

金华迪加现场活动大屏幕系统的/ajax_act_set_bgmusic.php接口存在SQL时间盲注漏洞，攻击者可通过构造含SLEEP函数的恶意plugname参数，利用响应时间差执行时间盲注，窃取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3934646.html
- https://cn-sec.com/archives/3933087.html
- https://cn-sec.com/archives/4115868.html
- https://www.ddpoc.com/DVB-2025-9019.html
- https://ddpoc.com/DVB-2025-9045.html
- https://cn-sec.com/archives/tag/%E9%87%91%E5%8D%8E%E8%BF%AA%E5%8A%A0%E7%8E%B0%E5%9C%BA%E5%A4%A7%E5%B1%8F%E4%BA%92%E5%8A%A8%E7%B3%BB%E7%BB%9F
- https://zhuanlan.zhihu.com/p/1932214870562047555
