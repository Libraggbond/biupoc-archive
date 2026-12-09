---
title: JeecgBoot 积木报表 /jmreport/getDataSourceByPage 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: jeecg
product: JeecgBoot
published: '2026-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/t7Wvxbwewd_NjyWzid-wPURfFzYqCHHueS4zL7sj-NpM8g_gnojyXenWSpdOgYybNP8tfQq5yG_mXU7LyZJKjowkhqSZwVyLiA6H6ARr7EyT_DBgnakfPH5m6C4FsMbXIl4
references:
- https://github.com/jeecgboot/jimureport/issues/4482
- https://cn-sec.com/archives/4890324.html
- https://zone.ci/secarticles/wx/481980.html
- https://zone.ci/secarticles/wx/484350.html
- https://cn-sec.com/archives/4870967.html
- https://cn-sec.com/archives/4199000.html
---

# JeecgBoot 积木报表 /jmreport/getDataSourceByPage 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t7Wvxbwewd_NjyWzid-wPURfFzYqCHHueS4zL7sj-NpM8g_gnojyXenWSpdOgYybNP8tfQq5yG_mXU7LyZJKjowkhqSZwVyLiA6H6ARr7EyT_DBgnakfPH5m6C4FsMbXIl4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：JeecgBoot
- **收录日期**：2026-07-20
- **PoC 状态**：Not yet public

## 描述

JeecgBoot 是北京国炬信息技术有限公司推出的企业级低代码开发平台，提供在线表单、工作流、报表、权限管理、代码生成等能力，适用于政企信息化系统、业务管理平台和快速应用开发场景。JeecgBoot 积木报表 /jmreport/getDataSourceByPage 接口存在信息泄露漏洞，攻击者可在未授权情况下获取敏感数据源配置信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/jeecgboot/jimureport/issues/4482
- https://cn-sec.com/archives/4890324.html
- https://zone.ci/secarticles/wx/481980.html
- https://zone.ci/secarticles/wx/484350.html
- https://cn-sec.com/archives/4870967.html
- https://cn-sec.com/archives/4199000.html
