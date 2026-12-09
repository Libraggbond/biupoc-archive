---
title: 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/config/findAuditors.do 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2026-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/a5tPenTjBXmGwcEWm5BSXQX8SklgJB70XMucOq3iKIwNM-1w7Qr5Qi52ghRCfaihdDo9ZjAFW7Qd4a3_OerAw-du4ndljCu0s1aheLXbXHVbWih04FH-YOj7IO59Y_LTC8hScgbO4gjXYH6HKz0_DKIdjA
references:
- https://mrxn.net/jswz/trwfe-data-leak.html
- https://security.zone.ci/secarticles/wx/486257.html
- https://www.gm7.org/archives/30547
---

# 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/config/findAuditors.do 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a5tPenTjBXmGwcEWm5BSXQX8SklgJB70XMucOq3iKIwNM-1w7Qr5Qi52ghRCfaihdDo9ZjAFW7Qd4a3_OerAw-du4ndljCu0s1aheLXbXHVbWih04FH-YOj7IO59Y_LTC8hScgbO4gjXYH6HKz0_DKIdjA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2026-03-13
- **PoC 状态**：Not yet public

## 描述

系统/trwfe/login.jsp/.%2e/config/findAuditors.do 接口存在配置信息泄露漏洞，未对敏感数据进行脱敏处理或权限控制。未经验证直接返回全量用户数据，包含用户ID、姓名、邮箱账号及密码哈希值、电话号码。该响应暴露了所有系统用户的核心身份信息，属于典型的不安全直接对象引用或数据未授权访问漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/trwfe-data-leak.html
- https://security.zone.ci/secarticles/wx/486257.html
- https://www.gm7.org/archives/30547
