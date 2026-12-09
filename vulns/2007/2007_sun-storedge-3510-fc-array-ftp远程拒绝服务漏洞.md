---
title: Sun StorEdge 3510 FC Array FTP远程拒绝服务漏洞
cve: ''
severity: 低危
type: 未授权访问
vendor: ''
product: Sun StorEdge 3510 FC Array
published: '2007-10-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TaJp3W3glYCFgeoXN0TdoSktzmoctlELnMQfoCXiOo0XBd6B_xA0_1u8_uYIMrvqvx0BKelkSasOU6eQO18MtJbdqTQG5nbVCRt3UW3CSyjW
references:
- https://stack.chaitin.com/vuldb/detail/9aa9aadd-57f1-438e-bb12-ee0a5236bc45
---

# Sun StorEdge 3510 FC Array FTP远程拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TaJp3W3glYCFgeoXN0TdoSktzmoctlELnMQfoCXiOo0XBd6B_xA0_1u8_uYIMrvqvx0BKelkSasOU6eQO18MtJbdqTQG5nbVCRt3UW3CSyjW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：未授权访问
- **影响产品**：Sun StorEdge 3510 FC Array
- **收录日期**：2007-10-17
- **PoC 状态**：Not yet public

## 描述

Sun StorEdge 3510 FC Array是企业级的数据管理解决方案。 Sun StorEdge 3510 FC Array的固件FTP服务实现上存在漏洞，远程特定用户可能导致拒绝服务。 访问了阵列的管理Ethernet接口所连接的管理网络的远程非特权用户可以导致阵列不响应数据服务。 如果出现了上述漏洞，从受影响阵列请求了I/O服务的主机可能报告I/O请求超时，最终从阵列离线， 阵列事件日志中可能出现类似于以下的消息： Tue Jan 24 14:03:06 2007 [Primary] Warning Memory Not Sufficient to Fully Support Current Config ...

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/9aa9aadd-57f1-438e-bb12-ee0a5236bc45
