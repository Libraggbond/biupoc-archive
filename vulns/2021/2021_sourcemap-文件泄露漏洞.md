---
title: SourceMap 文件泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: SourceMap
published: '2021-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VTUpmx56JEwdsILfxjN0YbECBXYA6X1UMBlxIM2AT4DjA4quTCwaa-o6ZY94UmwRIGJHiZtG9w
references:
- https://blog.csdn.net/u011975363/article/details/125694154
- https://szczecin.github.io/2024/06/13/SourceMap-Reverse/
- https://comate.baidu.com/zh/page/p83p0gp8wvk
- https://github.com/insightglacier/SourceMapX
- https://juejin.cn/post/7190933584864575548
- https://developer.aliyun.com/article/1507209
- https://www.sqlsec.com/2024/05/jsmap.html
- https://www.cnblogs.com/zhibing/p/16893835.html
- https://blog.csdn.net/lyink001/article/details/128341235
- https://cloud.tencent.com/developer/article/2149039
- https://medium.com/h7w/finding-vulnerabilities-via-exposed-source-maps-11d3e441b6aa
- https://blog.sentry.security/abusing-exposed-sourcemaps/
- https://security.stackexchange.com/questions/256027/what-is-a-source-maps-vulnerability
- https://escape.tech/blog/apple-app-store-source-map-leak/
- https://www.acunetix.com/vulnerabilities/web/javascript-source-map-detected/
---

# SourceMap 文件泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VTUpmx56JEwdsILfxjN0YbECBXYA6X1UMBlxIM2AT4DjA4quTCwaa-o6ZY94UmwRIGJHiZtG9w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：SourceMap
- **收录日期**：2021-03-11
- **PoC 状态**：Not yet public

## 描述

网站敏感文件泄露漏洞，存在可能被攻击者窃取备份文件的风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/u011975363/article/details/125694154
- https://szczecin.github.io/2024/06/13/SourceMap-Reverse/
- https://comate.baidu.com/zh/page/p83p0gp8wvk
- https://github.com/insightglacier/SourceMapX
- https://juejin.cn/post/7190933584864575548
- https://developer.aliyun.com/article/1507209
- https://www.sqlsec.com/2024/05/jsmap.html
- https://www.cnblogs.com/zhibing/p/16893835.html
- https://blog.csdn.net/lyink001/article/details/128341235
- https://cloud.tencent.com/developer/article/2149039
- https://medium.com/h7w/finding-vulnerabilities-via-exposed-source-maps-11d3e441b6aa
- https://blog.sentry.security/abusing-exposed-sourcemaps/
- https://security.stackexchange.com/questions/256027/what-is-a-source-maps-vulnerability
- https://escape.tech/blog/apple-app-store-source-map-leak/
- https://www.acunetix.com/vulnerabilities/web/javascript-source-map-detected/
