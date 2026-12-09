---
title: 灵当CRM存在xss漏洞
cve: ''
severity: 低危
type: XSS
vendor: 灵当
product: 灵当CRM
published: '2024-01-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OKmJbdNzahvSg7HlAeMU45swKMwKRJl7BaahMxkCfTBpS4Htl9poUL72bFlJ1aMd04Wr
references:
- https://www.ddpoc.com/DVB-2024-5854.html
---

# 灵当CRM存在xss漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OKmJbdNzahvSg7HlAeMU45swKMwKRJl7BaahMxkCfTBpS4Htl9poUL72bFlJ1aMd04Wr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：灵当CRM
- **收录日期**：2024-01-02
- **PoC 状态**：Not yet public

## 描述

上海灵当信息科技有限公司-灵当CRM管理控制后台存在未授权访问漏洞，灵当CRM为企业提供客户管理数字化、销售管理自动化、服务管理智能化、项目管理一体化的个性化CRM行业解决方案，构建全生命周期的数字化管理体系。该漏洞存在于灵当CRM的管理控制后台登录页面，攻击者可通过注入xss代码，获取用户cookie。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-5854.html
