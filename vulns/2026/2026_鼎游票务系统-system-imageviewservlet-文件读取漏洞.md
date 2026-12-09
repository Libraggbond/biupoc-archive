---
title: 鼎游票务系统 /system/ImageViewServlet 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 鼎游票务系统
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7keSsq_G2ORbsSgysvJcOAyu1e5gIw6QEbg5z0N9M8b61mdLw1mINU0eJ_oYx3spQSb2Ccs7ENopJHNmCGONTuO__y29PZ6atlKCBZeXOopLAnOphbDRs1A
references:
- https://www.gm7.org/archives/109904
- https://zone.ci/secarticles/wx/541246.html
- http://wiki.tidesec.com/log
- https://www.gm7.org/archives/108339
- https://bdziyi.com/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6/
- https://blog.h-acker.cn/forums
---

# 鼎游票务系统 /system/ImageViewServlet 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7keSsq_G2ORbsSgysvJcOAyu1e5gIw6QEbg5z0N9M8b61mdLw1mINU0eJ_oYx3spQSb2Ccs7ENopJHNmCGONTuO__y29PZ6atlKCBZeXOopLAnOphbDRs1A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：鼎游票务系统
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

鼎游票务系统是鼎游科技有限公司（Dingyou Technology）开发的专业票务管理系统，广泛应用于旅游景区、场馆、剧院等票务销售和管理场景。该系统提供票务预订、订单管理、渠道对接、数据分析等核心功能，支持线上线下多渠道销售，是智慧旅游和场馆数字化转型的重要解决方案。鼎游票务系统 /system/ImageViewServlet 接口存在文件读取漏洞，攻击者可读取服务器敏感文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/109904
- https://zone.ci/secarticles/wx/541246.html
- http://wiki.tidesec.com/log
- https://www.gm7.org/archives/108339
- https://bdziyi.com/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6/
- https://blog.h-acker.cn/forums
