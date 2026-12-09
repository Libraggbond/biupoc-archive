---
title: Apache ofbiz xml-rpc页面反序列漏洞
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: apache
product: Apache OFBiz
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EKpLvVukfeQM5dSqVfTlI_TKz6zXjukrgBmVvwjt0U1eZSREEz6MjVerMpDd61v-dbL6kG4-E3XRrwrE36kOgvswY8o
references:
- https://www.ddpoc.com/DVB-2021-2258.html
---

# Apache ofbiz xml-rpc页面反序列漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EKpLvVukfeQM5dSqVfTlI_TKz6zXjukrgBmVvwjt0U1eZSREEz6MjVerMpDd61v-dbL6kG4-E3XRrwrE36kOgvswY8o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：Apache OFBiz
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

ApacheOFBiz是美国阿帕奇（Apache）软件基金会的一套企业资源计划（ERP）系统。该系统提供了一整套基于Java的Web应用程序组件和工具。其中ApacheOFBiz 17.12.04以下版本xml-rpc页面存在反序列化漏洞，攻击者可通过访问未授权接口，构造特定的xmlrpchttp请求，造成远程代码执行。目前厂商已发布最新版本，请受影响用户及时下载并更新至最新版本。官方链接如下：https://ofbiz.apache.org/security.html

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2258.html
