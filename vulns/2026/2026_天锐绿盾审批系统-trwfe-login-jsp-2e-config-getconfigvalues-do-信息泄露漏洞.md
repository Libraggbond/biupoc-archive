---
title: 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/config/getConfigValues.do 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2026-03-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9SVrinP40dieE3udUr1GhGBKFQI4-UTH0SPhtq1QTfSBESJsQ895a2kl-eUIocjqzzmln3l1Nti-TGyMkF403PCDbGHaCbPYpgHaptesXVDGWTF7-F9BNXSgTkKccjkLajCxAA5mJtoLPOSPy4mDvKShDhQ
references:
- https://mrxn.net/jswz/trwfe-data-leak.html
- https://security.zone.ci/secarticles/wx/486257.html
- https://www.gm7.org/archives/30547
- https://avd.aliyun.com/detail?id=AVD-2024-1731013
- https://zone.ci/aliyun/ali_nonvd/371272.html
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-25622
---

# 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/config/getConfigValues.do 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9SVrinP40dieE3udUr1GhGBKFQI4-UTH0SPhtq1QTfSBESJsQ895a2kl-eUIocjqzzmln3l1Nti-TGyMkF403PCDbGHaCbPYpgHaptesXVDGWTF7-F9BNXSgTkKccjkLajCxAA5mJtoLPOSPy4mDvKShDhQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2026-03-09
- **PoC 状态**：Not yet public

## 描述

系统 /trwfe/login.jsp/.%2e/config/getConfigValues.do 接口存在配置信息泄露漏洞，未对敏感数据进行脱敏处理或权限控制。返回的JSON数据中包含了企业微信凭证(corpid/secret/agentid)、邮箱账号密码(sendmail.login/password)、钉钉应用key(ding.appkey)、移动端应用密钥(mi.secret/hw.secret)、系统版本号以及数据库配置信息。这些敏感信息本应仅限服务端内部使用，却通过HTTP接口直接暴露给客户端，导致关键凭证泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/trwfe-data-leak.html
- https://security.zone.ci/secarticles/wx/486257.html
- https://www.gm7.org/archives/30547
- https://avd.aliyun.com/detail?id=AVD-2024-1731013
- https://zone.ci/aliyun/ali_nonvd/371272.html
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-25622
