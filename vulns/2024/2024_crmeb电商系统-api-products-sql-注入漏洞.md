---
title: CRMEB电商系统 /api/products SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: crmeb
product: CRMEB
published: '2024-06-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/j-E-gmViURAwtU-vyRU-7U34a6lAKQ4FeI9tunPu2bcBhoY_le2USHRAN6ciNYCN6rez6QGp5CblY4YwsgnxTfCZYSFQa2ZdFt1l
references:
- https://gobysec.net/updates#CRMEB
---

# CRMEB电商系统 /api/products SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/j-E-gmViURAwtU-vyRU-7U34a6lAKQ4FeI9tunPu2bcBhoY_le2USHRAN6ciNYCN6rez6QGp5CblY4YwsgnxTfCZYSFQa2ZdFt1l) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：CRMEB
- **收录日期**：2024-06-21
- **PoC 状态**：Not yet public

## 描述

CRMEB电商系统是一款由西安众邦网络科技有限公司打造的全栈式电商解决方案，旨在为开发者和商家提供高性能、智能化的电商平台服务。该系统集成了CRM（客户关系管理）、ERP（企业资源规划）和EB（电子商务）的功能，通过深度结合这些功能，帮助用户快速构建稳定且功能丰富的在线商城。是一款全开源可商用的系统，前后端分离开发，全部100%开源，在小程序、公众号、H5、APP、PC端都能用，使用方便，二开方便！安装使用也很简单！使用文档、接口文档、数据字典、二开文档、视频教程，各种资料应有尽有，就算你是技术小白，也能轻松上手！CRMEB电商系统&nbsp;/api/products 存在SQL注入漏洞，攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#CRMEB
