---
title: RMI-JMX 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: RMI-JMX
published: '2024-09-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bSRm0KeRToRLUobxipdun4YWF1v072F22fksqe0phXJEXVhWrhrSXh788OT9sQ9Csjuvj8fzAoI
references:
- https://github.com/rambleZzz/jmxbfGUI
- https://www.cnblogs.com/0x28/p/15685164.html
- https://comate.baidu.com/zh/page/6u32irbq5tm
- http://x-f1v3.github.io/blog/1575618238391.html
- https://nosec.org/m/share/2544.html
- https://cloud.tencent.com/developer/article/2472080
- https://zhuanlan.zhihu.com/p/709589234
- https://www.anquanke.com/post/id/85442
- https://www.acunetix.com/vulnerabilities/web/java-management-extensions-jmx-rmi-service-detected/
- https://blog.51cto.com/u_16175523/6758311
- https://www.synack.com/exploits-explained/exploits-explained-java-jmxs-exploitation-problems-and-resolutions/
- https://stackoverflow.com/questions/67840215/tomcat-9-jmx-rmi-authentication-vulnerability
- https://rabobank.jobs/en/techblog/jmx-the-best-buddy-of-every-red-teamer-marcin-wolak/
- https://trailhead.salesforce.com/trailblazer-community/feed/0D5KX00000kS7Y80AK
- https://solarwindscore.my.site.com/SuccessCenter/s/article/JAVA-JMX-interface-vulnerability
- https://medium.com/@ybhalerao00/how-i-gained-rce-without-triggering-the-edr-3d03c0c2c101
- https://forums.oracle.com/ords/apexds/post/weblogic-12c-vulnerability-issue-java-jmx-rmi-accessible-wi-2988
- https://www.sentinelone.com/vulnerability-database/cve-2021-41766/
- https://www.sentinelone.com/vulnerability-database/cve-2020-11971/
- https://scanitex.com/en/resources/ports/tcp/1099
- https://portal.microfocus.com/s/article/KM000036677
---

# RMI-JMX 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bSRm0KeRToRLUobxipdun4YWF1v072F22fksqe0phXJEXVhWrhrSXh788OT9sQ9Csjuvj8fzAoI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：RMI-JMX
- **收录日期**：2024-09-26
- **PoC 状态**：Not yet public

## 描述

JMX 是用于监视和管理正在运行的 Java 虚拟机。这个远程对象是启动 JMX 连接的入口点。客户端调用 newClient 方法通常会传递一个包含连接选项(例如凭据)的 HashMap。如果没有配置凭据认证，则会导致远程代码执行等安全问题

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/rambleZzz/jmxbfGUI
- https://www.cnblogs.com/0x28/p/15685164.html
- https://comate.baidu.com/zh/page/6u32irbq5tm
- http://x-f1v3.github.io/blog/1575618238391.html
- https://nosec.org/m/share/2544.html
- https://cloud.tencent.com/developer/article/2472080
- https://zhuanlan.zhihu.com/p/709589234
- https://www.anquanke.com/post/id/85442
- https://www.acunetix.com/vulnerabilities/web/java-management-extensions-jmx-rmi-service-detected/
- https://blog.51cto.com/u_16175523/6758311
- https://www.synack.com/exploits-explained/exploits-explained-java-jmxs-exploitation-problems-and-resolutions/
- https://stackoverflow.com/questions/67840215/tomcat-9-jmx-rmi-authentication-vulnerability
- https://rabobank.jobs/en/techblog/jmx-the-best-buddy-of-every-red-teamer-marcin-wolak/
- https://trailhead.salesforce.com/trailblazer-community/feed/0D5KX00000kS7Y80AK
- https://solarwindscore.my.site.com/SuccessCenter/s/article/JAVA-JMX-interface-vulnerability
- https://medium.com/@ybhalerao00/how-i-gained-rce-without-triggering-the-edr-3d03c0c2c101
- https://forums.oracle.com/ords/apexds/post/weblogic-12c-vulnerability-issue-java-jmx-rmi-accessible-wi-2988
- https://www.sentinelone.com/vulnerability-database/cve-2021-41766/
- https://www.sentinelone.com/vulnerability-database/cve-2020-11971/
- https://scanitex.com/en/resources/ports/tcp/1099
- https://portal.microfocus.com/s/article/KM000036677
