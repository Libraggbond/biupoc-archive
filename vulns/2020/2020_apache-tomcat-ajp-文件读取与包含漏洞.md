---
title: Apache Tomcat AJP 文件读取与包含漏洞
cve: ''
severity: 严重
type: 其他
vendor: apache
product: Apache Tomcat
published: '2020-02-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fPRe7S8DJQwWT2pKmjCqUWvxl1LDvQnWacnYWw74rPx382RVa8evd5sX6MMAdj2dXOZAo924FdnfRHdAbeg05iuDN-ynYaTW
references: []
---

# Apache Tomcat AJP 文件读取与包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fPRe7S8DJQwWT2pKmjCqUWvxl1LDvQnWacnYWw74rPx382RVa8evd5sX6MMAdj2dXOZAo924FdnfRHdAbeg05iuDN-ynYaTW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：Apache Tomcat
- **收录日期**：2020-02-25
- **PoC 状态**：Not yet public

## 描述

Apache Tomcat是由Apache软件基金会属下Jakarta项目开发的Servlet容器。默认情况下，Apache Tomcat会开启AJP连接器，方便与其他Web服务器通过AJP协议进行交互。但Apache Tomcat在AJP协议的实现上存在漏洞，导致攻击者可以通过发送恶意的AJP请求，可以读取或者包含Web应用根目录下的任意文件，如果存在文件上传功能，将可以导致任意代码执行。漏洞利用AJP服务端口实现攻击，未开启AJP服务对外不受漏洞影响（tomcat默认将AJP服务开启并绑定至0.0.0.0）。长亭应急响应中心提醒 Apache Tomcat用户尽快排查AJP端口对外情况并采取安全措施阻止漏洞攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
