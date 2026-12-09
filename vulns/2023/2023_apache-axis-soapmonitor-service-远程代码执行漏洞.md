---
title: Apache Axis SOAPMonitor Service 远程代码执行漏洞
cve: ''
severity: 中危
type: 反序列化漏洞
vendor: apache
product: Apache Axis SOAPMonitor Service
published: '2023-06-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FZ-MZk5dgitF-m5JVG8WgZ7b_pmyw475JxtrqqZhwVcywj9-X4WmQlepYrIoJxIjSRuq81X-y6tmhGBDtt358CcboTxxS9S6XkFDyI-QwtXdmFs
references:
- https://github.com/Threekiii/Awesome-POC/blob/master/%E4%B8%AD%E9%97%B4%E4%BB%B6%E6%BC%8F%E6%B4%9E/Apache%20Axis%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2019-0227.md
- https://github.com/Fnzer0/Axis-RCE
- https://juejin.cn/post/6961396231306215432
- https://avd.aliyun.com/detail?id=AVD-2019-0227
- https://www.secrss.com/articles/12003
- https://rhinosecuritylabs.com/application-security/cve-2019-0227-expired-domain-rce-apache-axis/
- https://www.cnblogs.com/0x28/p/14380450.html
- https://zhuanlan.zhihu.com/p/137756274
- https://www.exploit-db.com/exploits/46682
- https://blog.nsfocus.net/apache-axis-cve-2019-0227/
- https://github.com/advisories/GHSA-rmqp-9w4c-gc7w
- https://www.sentinelone.com/vulnerability-database/cve-2023-40743/
---

# Apache Axis SOAPMonitor Service 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FZ-MZk5dgitF-m5JVG8WgZ7b_pmyw475JxtrqqZhwVcywj9-X4WmQlepYrIoJxIjSRuq81X-y6tmhGBDtt358CcboTxxS9S6XkFDyI-QwtXdmFs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：反序列化漏洞
- **影响产品**：Apache Axis SOAPMonitor Service
- **收录日期**：2023-06-14
- **PoC 状态**：Not yet public

## 描述

Apache Axis 是一个开源的SOAP（Simple Object Access Protocol）引擎，它可以在Java环境中实现跨平台和跨语言的Web服务。 在Apache Axis 启动时，会在本地开放一个TCP服务端口，支持二进制流数据的输入，其中未对数据进行校验存在反序列化漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Awesome-POC/blob/master/%E4%B8%AD%E9%97%B4%E4%BB%B6%E6%BC%8F%E6%B4%9E/Apache%20Axis%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2019-0227.md
- https://github.com/Fnzer0/Axis-RCE
- https://juejin.cn/post/6961396231306215432
- https://avd.aliyun.com/detail?id=AVD-2019-0227
- https://www.secrss.com/articles/12003
- https://rhinosecuritylabs.com/application-security/cve-2019-0227-expired-domain-rce-apache-axis/
- https://www.cnblogs.com/0x28/p/14380450.html
- https://zhuanlan.zhihu.com/p/137756274
- https://www.exploit-db.com/exploits/46682
- https://blog.nsfocus.net/apache-axis-cve-2019-0227/
- https://github.com/advisories/GHSA-rmqp-9w4c-gc7w
- https://www.sentinelone.com/vulnerability-database/cve-2023-40743/
