---
title: 金和OA /C6/ajax/UserWebControl.UserSelect.AjaxServiceMethod,UserWebControl.UserSelect.ashx 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露,两高一弱2025
vendor: 金和
product: 金和OA
published: '2025-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZVx3vKcfbB4IMDfsH_-ne3u4OE0ADUmVbI6D0kW1LBMvq62eLAd3AtYJxZA2IU9fcY5mLViAEUKVmje55NSNOI_R1pdm-ndPRSCet8M0G_-IHn2SX1LOmHtVqZtf_CU-61SkizZ1tqqmOW6dE7Q
references:
- https://blog.csdn.net/luochen2436/article/details/135371860
- https://www.ddpoc.com/DVB-2025-10084.html
- https://www.ddpoc.com/DVB-2024-6339.html
- https://blog.csdn.net/luochen2436/category_12528180.html
---

# 金和OA /C6/ajax/UserWebControl.UserSelect.AjaxServiceMethod,UserWebControl.UserSelect.ashx 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZVx3vKcfbB4IMDfsH_-ne3u4OE0ADUmVbI6D0kW1LBMvq62eLAd3AtYJxZA2IU9fcY5mLViAEUKVmje55NSNOI_R1pdm-ndPRSCet8M0G_-IHn2SX1LOmHtVqZtf_CU-61SkizZ1tqqmOW6dE7Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露,两高一弱2025
- **影响产品**：金和OA
- **收录日期**：2025-07-10
- **PoC 状态**：Not yet public

## 描述

金和OA是一款企事业单位协同办公系统。该漏洞存在于UserWebControl.UserSelect.ashx接口，由于未对用户请求进行充分验证，攻击者可以通过构造特定的POST请求泄露敏感用户信息（如用户ID、用户名）。此漏洞可能导致身份伪造或权限提升攻击，尤其是当泄露信息包含高权限账户或密码哈希时，风险进一步加剧。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/luochen2436/article/details/135371860
- https://www.ddpoc.com/DVB-2025-10084.html
- https://www.ddpoc.com/DVB-2024-6339.html
- https://blog.csdn.net/luochen2436/category_12528180.html
