---
title: unibox路由器 update_byod.php sql注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: unibox
published: '2025-07-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2v_DIHJQOitzUewMMscZ8DQENgGp2LgMjpZ84i1lJ-TrXEd4kBx4u_h6IKEspBD_M_ehvbo-sCWel_3f-9b2NHy3
references:
- https://github.com/kk12-30/2025hvv
- https://www.ddpoc.com/DVB-2024-6265.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/unibox%E8%B7%AF%E7%94%B1%E5%99%A8/unibox%E8%B7%AF%E7%94%B1%E5%99%A8postprosa%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
---

# unibox路由器 update_byod.php sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2v_DIHJQOitzUewMMscZ8DQENgGp2LgMjpZ84i1lJ-TrXEd4kBx4u_h6IKEspBD_M_ehvbo-sCWel_3f-9b2NHy3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：unibox
- **收录日期**：2025-07-02
- **PoC 状态**：Not yet public

## 描述

unibox路由器 update_byod.php存在sql注入漏洞，攻击者能够通过构造特殊的HTTP请求参数注入恶意SQL代码，从而绕过身份验证、窃取数据库中的敏感信息或直接获取路由器控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kk12-30/2025hvv
- https://www.ddpoc.com/DVB-2024-6265.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/unibox%E8%B7%AF%E7%94%B1%E5%99%A8/unibox%E8%B7%AF%E7%94%B1%E5%99%A8postprosa%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
