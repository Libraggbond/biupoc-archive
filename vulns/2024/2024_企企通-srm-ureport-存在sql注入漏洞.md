---
title: 企企通 SRM ureport 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 企企通SRM
published: '2024-07-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2tKv1XIh-JD3F0sU0SoLspR_vfuQnPGKbgCY2xnXiUWo6muYib8JQB1FSke1rHHMnTYOePdaReGRq0cdD0R7k6cw1wTpxw
references:
- https://www.ddpoc.com/DVB-2024-7380.html
---

# 企企通 SRM ureport 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2tKv1XIh-JD3F0sU0SoLspR_vfuQnPGKbgCY2xnXiUWo6muYib8JQB1FSke1rHHMnTYOePdaReGRq0cdD0R7k6cw1wTpxw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：企企通SRM
- **收录日期**：2024-07-02
- **PoC 状态**：Not yet public

## 描述

企企通 SRM是深圳市企企通科技旗下一款企业供应链及采购数字化协同平台。企企通 SRM ureport 存在SQL注入漏洞，攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7380.html
