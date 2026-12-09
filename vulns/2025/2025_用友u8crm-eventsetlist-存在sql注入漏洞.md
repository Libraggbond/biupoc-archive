---
title: 用友U8CRM eventsetlist 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8+
published: '2025-03-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BIdLkjsoRaV98wIdXu2lDB4KYgQPyYZaEvcArSxSqbC-AUVvfJRhABFTJC35U7HTdOiYNy6TOGTKtrPGPIfb3rE7B0VnaVI7zQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3eventseteventsetlist.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2025-8955.html
- https://www.secevery.com/toBugInfo?id=1857384281234259970
- https://cn-sec.com/archives/3986855.html
- https://cn-sec.com/archives/3896559.html
- https://get-shell.com/forum/1813.html
---

# 用友U8CRM eventsetlist 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BIdLkjsoRaV98wIdXu2lDB4KYgQPyYZaEvcArSxSqbC-AUVvfJRhABFTJC35U7HTdOiYNy6TOGTKtrPGPIfb3rE7B0VnaVI7zQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8+
- **收录日期**：2025-03-12
- **PoC 状态**：Not yet public

## 描述

用友U8 CRM客户关系管理系统是一款专业的企业级CRM软件，旨在帮助企业高效管理客户关系、提升销售业绩和提供优质的客户服务。用友U8CRM 在eventsetlist 接口存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3eventseteventsetlist.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2025-8955.html
- https://www.secevery.com/toBugInfo?id=1857384281234259970
- https://cn-sec.com/archives/3986855.html
- https://cn-sec.com/archives/3896559.html
- https://get-shell.com/forum/1813.html
