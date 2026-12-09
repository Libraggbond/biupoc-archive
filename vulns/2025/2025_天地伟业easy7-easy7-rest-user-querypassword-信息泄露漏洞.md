---
title: 天地伟业Easy7 /Easy7/rest/user/queryPassword 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: 天地伟业
product: 天地伟业Easy7
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tXYtePU3QXyvTxSRmjyNpiyG7Zjt8J6NS6lxLkJqEtF-eNZ0ey4IKy5CWLA2GJmolox9mzj-9i5E_aJSwVUpMlTiBWPb7eIU-qQw-ptSp6IthVj7PJ1NBZqLZQ
references:
- https://mrxn.net/jswz/easy7-user-queryPassword-data-leak.html
- https://cn-sec.com/archives/4706194.html
- https://www.gm7.org/archives/46904
- https://security.zone.ci/secarticles/wx/502366.html
- https://www.cnblogs.com/hacktwohub/p/19876614
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-39060
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
---

# 天地伟业Easy7 /Easy7/rest/user/queryPassword 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tXYtePU3QXyvTxSRmjyNpiyG7Zjt8J6NS6lxLkJqEtF-eNZ0ey4IKy5CWLA2GJmolox9mzj-9i5E_aJSwVUpMlTiBWPb7eIU-qQw-ptSp6IthVj7PJ1NBZqLZQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：天地伟业Easy7
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

天地伟业Easy7中存在一个信息泄露漏洞，攻击者可以通过访问特定的URL路径/Easy7/rest/user/queryPassword获取系统用户信息。攻击者可通过构造特定请求读取系统登录密码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/easy7-user-queryPassword-data-leak.html
- https://cn-sec.com/archives/4706194.html
- https://www.gm7.org/archives/46904
- https://security.zone.ci/secarticles/wx/502366.html
- https://www.cnblogs.com/hacktwohub/p/19876614
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-39060
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
