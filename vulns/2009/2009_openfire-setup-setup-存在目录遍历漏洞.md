---
title: Openfire /setup/setup-/ 存在目录遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: igniterealtime
product: Openfire
published: '2009-03-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZXyO_LAYN0AEm3_I40qfsa744oFnXl_SifMYXayrAW0TXfLbJ5h0amfa4KhSUXuJ-a0ZTpNASaLuD1SLsF7yk9RgHtIhtw
references:
- https://github.com/igniterealtime/Openfire/security/advisories/GHSA-gw42-f939-fhvm
- https://nvd.nist.gov/vuln/detail/cve-2023-32315
- https://www.tenable.com/plugins/was/114197
- https://www.sentinelone.com/vulnerability-database/cve-2023-32315/
- https://stack.chaitin.com/vuldb/detail/37ab1d4b-a862-43cb-a65f-df075540a7ab
- https://vsociety.medium.com/cve-2023-32315-path-traversal-in-openfire-leads-to-rce-10f988e06236
- https://security.snyk.io/vuln/SNYK-JAVA-ORGIGNITEREALTIMEOPENFIRE-5596894
- https://www.seqrite.com/zh-CN/blog/critical-security-alert-cve-2023-32315-vulnerability-in-openfire-xmpp-server/
- https://www.wangsu.com/news/content/blog/3614
- https://0xf4n9x.github.io/cve-2023-32315-openfire-auth-bypass.html
- https://blog.certcube.com/openfire-admin-auth-bypass-cve-2023-32315/
- https://www.tenablecloud.cn/plugins/was/114197
- https://discourse.igniterealtime.org/t/cve-2023-32315-openfire-vulnerability-update/93166
- https://appcheck-ng.com/cve-2023-32315/
- https://app.opencve.io/cve/?vendor=igniterealtime
- https://ethicalhacking.uk/cve-2023-32315-understanding-the-openfire-admin-console-path-traversal/
- https://www.secrss.com/articles/55627
---

# Openfire /setup/setup-/ 存在目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZXyO_LAYN0AEm3_I40qfsa744oFnXl_SifMYXayrAW0TXfLbJ5h0amfa4KhSUXuJ-a0ZTpNASaLuD1SLsF7yk9RgHtIhtw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Openfire
- **收录日期**：2009-03-24
- **PoC 状态**：Not yet public

## 描述

Openfire（前称Wildfire）是IgniteRealtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 在对openfire管理接口的认证中，Tomcat应用服务器中的过滤器org.jivesoftware.admin.AuthCheckFilter确保仅有通过认证的用户才可以访问管理接口，否则将会被重新定向到登录页面。Openfire中的一个错误可能导致无需管理用户凭据便访问内部功能。 部署描述符(web.xml)配置了一些AuthCheckFilter的exclude值： <filter> <filter-name>AuthCheck</filter-name> <filter-class>org.jivesoftware.admin.AuthCheckFilter</filter-class> <init-param> <param-name>excludes</param-name> <param-value>login.jsp,index.jsp?logout=true,setup/index.jsp, setup/setup-,.gif,.png,error-serverdown.jsp</param-value> </init-param> </filter> 如果请求URL包含有任意Exclude字符串的话，就可以绕过检查机制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/igniterealtime/Openfire/security/advisories/GHSA-gw42-f939-fhvm
- https://nvd.nist.gov/vuln/detail/cve-2023-32315
- https://www.tenable.com/plugins/was/114197
- https://www.sentinelone.com/vulnerability-database/cve-2023-32315/
- https://stack.chaitin.com/vuldb/detail/37ab1d4b-a862-43cb-a65f-df075540a7ab
- https://vsociety.medium.com/cve-2023-32315-path-traversal-in-openfire-leads-to-rce-10f988e06236
- https://security.snyk.io/vuln/SNYK-JAVA-ORGIGNITEREALTIMEOPENFIRE-5596894
- https://www.seqrite.com/zh-CN/blog/critical-security-alert-cve-2023-32315-vulnerability-in-openfire-xmpp-server/
- https://www.wangsu.com/news/content/blog/3614
- https://0xf4n9x.github.io/cve-2023-32315-openfire-auth-bypass.html
- https://blog.certcube.com/openfire-admin-auth-bypass-cve-2023-32315/
- https://www.tenablecloud.cn/plugins/was/114197
- https://discourse.igniterealtime.org/t/cve-2023-32315-openfire-vulnerability-update/93166
- https://appcheck-ng.com/cve-2023-32315/
- https://app.opencve.io/cve/?vendor=igniterealtime
- https://ethicalhacking.uk/cve-2023-32315-understanding-the-openfire-admin-console-path-traversal/
- https://www.secrss.com/articles/55627
