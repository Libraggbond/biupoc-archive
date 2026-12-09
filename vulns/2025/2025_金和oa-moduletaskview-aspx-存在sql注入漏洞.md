---
title: 金和OA ModuleTaskView.aspx 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 金和
product: 金和OA
published: '2025-07-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jeZwV4iH-O5SWyU1S1KS6FzgAQVJRXrfzD9NXGhXeQuUz1fCYUpJF7BtvV86hRZTR8EbD0jCBiR-lmTZvDHc7OFYv8MT_5gGCLD44Kw
references:
- https://mrxn.net/jswz/jhsoft-ModuleTaskView-OriginID-sqli.html
- https://ddpoc.com/DVB-2025-9647.html
- http://clicksun.com.cn/mis/bbs/showapp.asp?id=32424
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://ddpoc.com/DVB-2026-10625.html
- https://hardware.clicksun.cn/mis/bbs/showapp.asp?id=33001
- https://github.com/kk12-30/2025hvv
---

# 金和OA ModuleTaskView.aspx 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jeZwV4iH-O5SWyU1S1KS6FzgAQVJRXrfzD9NXGhXeQuUz1fCYUpJF7BtvV86hRZTR8EbD0jCBiR-lmTZvDHc7OFYv8MT_5gGCLD44Kw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金和OA
- **收录日期**：2025-07-16
- **PoC 状态**：Not yet public

## 描述

金和OA C6 ModuleTaskView.aspx 接口处存在SQL注入漏洞，攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/jhsoft-ModuleTaskView-OriginID-sqli.html
- https://ddpoc.com/DVB-2025-9647.html
- http://clicksun.com.cn/mis/bbs/showapp.asp?id=32424
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://ddpoc.com/DVB-2026-10625.html
- https://hardware.clicksun.cn/mis/bbs/showapp.asp?id=33001
- https://github.com/kk12-30/2025hvv
