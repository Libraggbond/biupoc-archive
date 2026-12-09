---
title: 智邦国际ERP RecordPrint.ashx 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 智邦国际ERP
published: '2025-06-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uSfSABQwgDttmgaZ0GYwA_hTOa_FxPanVQrfNkhdR-ptra2BYJtYWnYiE63tNSnjcGae_2SVZTbQec_xHSmYV12AqSjpDHWT51sRfyCFxef1
references:
- https://www.ddpoc.com/DVB-2025-9252.html
- https://cn-sec.com/archives/4450988.html
- https://www.ddpoc.com/DVB-2021-2941.html
- https://cn-sec.com/archives/4058345.html
- https://www.ddpoc.com/DVB-2021-2919.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/tag/%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/page/24
---

# 智邦国际ERP RecordPrint.ashx 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uSfSABQwgDttmgaZ0GYwA_hTOa_FxPanVQrfNkhdR-ptra2BYJtYWnYiE63tNSnjcGae_2SVZTbQec_xHSmYV12AqSjpDHWT51sRfyCFxef1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：智邦国际ERP
- **收录日期**：2025-06-03
- **PoC 状态**：Not yet public

## 描述

智邦国际ERP系统是一款广泛应用于企业资源管理的软件，但其早期版本中存在一个名为 `RecordPrint.ashx`的SQL注入漏洞。攻击者可通过向该接口发送恶意构造的请求，利用未充分过滤的用户输入参数，向数据库注入恶意SQL语句。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9252.html
- https://cn-sec.com/archives/4450988.html
- https://www.ddpoc.com/DVB-2021-2941.html
- https://cn-sec.com/archives/4058345.html
- https://www.ddpoc.com/DVB-2021-2919.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/tag/%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/page/24
