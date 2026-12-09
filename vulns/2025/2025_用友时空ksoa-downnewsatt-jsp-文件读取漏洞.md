---
title: 用友时空KSOA downnewsatt.jsp 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 用友
product: 用友时空KSOA
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IhBEjgJCpTxVoH6VbCFWoy3KZ-zgIQrK_VcDG9EHmtedjlp0co1Say9zKPNjhOoM2l8Dnd2gT7su7m9Sas2fhuN4TqcjNHhV_MngIj5U
references:
- https://cn-sec.com/archives/4850911.html
- https://security.zone.ci/secarticles/wx/480768.html
- https://www.gm7.org/archives/24325
- https://www.ddpoc.com/DVB-2025-10360.html
- https://cn-sec.com/archives/tag/downnewsatt-jsp
- https://cn-sec.com/archives/2337564.html
- https://download.xray.cool/vul/453vul.pdf
- https://stack.chaitin.com/techblog/detail/180
---

# 用友时空KSOA downnewsatt.jsp 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IhBEjgJCpTxVoH6VbCFWoy3KZ-zgIQrK_VcDG9EHmtedjlp0co1Say9zKPNjhOoM2l8Dnd2gT7su7m9Sas2fhuN4TqcjNHhV_MngIj5U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：用友时空KSOA
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

用友时空KSOA系统的newspublish/downnewsatt.jsp页面存在任意文件读取漏洞，攻击者可通过向exclusivenm参数传入路径遍历字符（../../），读取服务器上的敏感文件，如配置文件、数据库凭证等信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4850911.html
- https://security.zone.ci/secarticles/wx/480768.html
- https://www.gm7.org/archives/24325
- https://www.ddpoc.com/DVB-2025-10360.html
- https://cn-sec.com/archives/tag/downnewsatt-jsp
- https://cn-sec.com/archives/2337564.html
- https://download.xray.cool/vul/453vul.pdf
- https://stack.chaitin.com/techblog/detail/180
