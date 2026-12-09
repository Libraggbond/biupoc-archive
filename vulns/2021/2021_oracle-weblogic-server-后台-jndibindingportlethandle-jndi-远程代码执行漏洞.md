---
title: Oracle WebLogic Server 后台 JNDIBindingPortlethandle JNDI 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: oracle
product: Oracle
published: '2021-01-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9J2zFA6HPPSa3L3ByQZc782TgqeriblhGZ_Oo0L8qTMZn4gMGp8uEiTZrcXttHOJlCkLSd1BhULmwZajIdTr4YU6ObRx709E7R-oRuyV0YP4DMFLabdTvG9XM84KZxjO0hihOdSBZ534PQY
references:
- https://zone.ci/aliyun/ali_nvd/103846.html
- https://www.yijinglab.com/specialized/20230302090916
- https://cloud.tencent.com/developer/article/2168621
- https://whippet0.github.io/2021/01/24/weblogic%20CVE-2021-2109/
- https://github.com/Al1ex/CVE-2021-2109
- https://avd.aliyun.com/detail?id=AVD-2021-2109
- https://y4er.com/posts/weblogic-cve-2021-2109-jndi-rce/
- https://www.anquanke.com/post/id/229383
- https://cn-sec.com/archives/255254.html
- https://cn-sec.com/archives/250103.html
---

# Oracle WebLogic Server 后台 JNDIBindingPortlethandle JNDI 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9J2zFA6HPPSa3L3ByQZc782TgqeriblhGZ_Oo0L8qTMZn4gMGp8uEiTZrcXttHOJlCkLSd1BhULmwZajIdTr4YU6ObRx709E7R-oRuyV0YP4DMFLabdTvG9XM84KZxjO0hihOdSBZ534PQY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Oracle
- **收录日期**：2021-01-20
- **PoC 状态**：Not yet public

## 描述

Oracle Fusion Middleware 的 Oracle WebLogic Server 产品（组件：控制台）中存在漏洞。受影响的受支持版本为 10.3.6.0.0、12.1.3.0.0、12.2.1.3.0、12.2.1.4.0 和 14.1.1.0.0。易于利用的漏洞允许通过 HTTP 进行网络访问的高权限攻击者破坏 Oracle WebLogic Server。成功攻击此漏洞可能会导致 Oracle WebLogic Server 被接管。 CVSS 3.1 基本分数 7.2（机密性、完整性和可用性影响）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/103846.html
- https://www.yijinglab.com/specialized/20230302090916
- https://cloud.tencent.com/developer/article/2168621
- https://whippet0.github.io/2021/01/24/weblogic%20CVE-2021-2109/
- https://github.com/Al1ex/CVE-2021-2109
- https://avd.aliyun.com/detail?id=AVD-2021-2109
- https://y4er.com/posts/weblogic-cve-2021-2109-jndi-rce/
- https://www.anquanke.com/post/id/229383
- https://cn-sec.com/archives/255254.html
- https://cn-sec.com/archives/250103.html
