---
title: 孚盟云CRM GetIcon.aspx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 孚盟云
product: 孚盟云
published: '2025-07-11 14:12:57'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vhExHJnoBBE1377r584b5C8KoAVnycSMvV1nKUElrOT55FU826UxNTHYzxomaSdAIE6V0Ch1q5MOHfKC6kliUCCvxa0
references:
- https://mrxn.net/jswz/fumacrm-geticon-fuid-sqli.html
- https://www.ddpoc.com/DVB-2025-9616.html
- https://cn-sec.com/archives/4391740.html
- https://www.wlaqsys.com/archives/category/web1/%E5%AD%9A%E7%9B%9F%E4%BA%91%E6%BC%8F%E6%B4%9E
- https://cn-sec.com/archives/4253444.html
- https://www.gm7.org/archives/15426
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5895.html
---

# 孚盟云CRM GetIcon.aspx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vhExHJnoBBE1377r584b5C8KoAVnycSMvV1nKUElrOT55FU826UxNTHYzxomaSdAIE6V0Ch1q5MOHfKC6kliUCCvxa0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云
- **收录日期**：2025-07-11 14:12:57
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-geticon-fuid-sqli.html
- https://www.ddpoc.com/DVB-2025-9616.html
- https://cn-sec.com/archives/4391740.html
- https://www.wlaqsys.com/archives/category/web1/%E5%AD%9A%E7%9B%9F%E4%BA%91%E6%BC%8F%E6%B4%9E
- https://cn-sec.com/archives/4253444.html
- https://www.gm7.org/archives/15426
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5895.html
