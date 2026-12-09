---
title: 东胜物流软件 /Shipping/FeeModifySource.aspx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流软件
published: '2025-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PnlAAvW9VQmiWQvzlQJZZ1ZnriGl4_BMz6s53LnpCPlJarlldn0y2ttUvDStVs7A7-EnFz64DmATIqk2Mmry4UTmTOvUnNrRe1dMvse4D9yWrx-XGiNTKhoDNlde
references:
- https://mrxn.net/jswz/dongsheng-Shipping-FeeModifySource-sqli.html
- https://cn-sec.com/archives/4885585.html
- https://www.ddpoc.com/DVB-2026-10579.html
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5/page/3
- https://cn-sec.com/archives/tag/%E6%BC%8F%E6%B4%9E%E8%AF%A6%E6%83%85/page/2
---

# 东胜物流软件 /Shipping/FeeModifySource.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PnlAAvW9VQmiWQvzlQJZZ1ZnriGl4_BMz6s53LnpCPlJarlldn0y2ttUvDStVs7A7-EnFz64DmATIqk2Mmry4UTmTOvUnNrRe1dMvse4D9yWrx-XGiNTKhoDNlde) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流软件
- **收录日期**：2025-12-19
- **PoC 状态**：Not yet public

## 描述

利用此漏洞，攻击者不仅可以探测数据库类型和版本（如Microsoft SQL Server），还可能进一步获取数据库中的管理员账号密码、客户信息、物流数据等敏感信息。在数据库权限较高的情况下，攻击者甚至可能向服务器写入恶意后门程序，最终完全控制服务器&nbsp;。公开信息显示，东胜物流软件存在多个SQL注入点，这表明其整体安全性存在隐患

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/dongsheng-Shipping-FeeModifySource-sqli.html
- https://cn-sec.com/archives/4885585.html
- https://www.ddpoc.com/DVB-2026-10579.html
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5/page/3
- https://cn-sec.com/archives/tag/%E6%BC%8F%E6%B4%9E%E8%AF%A6%E6%83%85/page/2
