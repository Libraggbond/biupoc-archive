---
title: HP 3COM/H3C Intelligent Management Center tftpserver WRQ远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Intelligent Management Center
published: '2011-05-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AqiXKbSpN56vzAVGQzDnH4XbRAnxnubGrM0P6fc-yBokTMy8uTT34BCVOqeyXV2jjcFvKPWqotC-tEoKJoe-VGFzrhWJLtlDvs6tEe71lcACAJmqPrmY9W-YCii9-5AcRvHKQ7k
references:
- https://www.nsfocus.net/vulndb/16820
- https://www.zerodayinitiative.com/advisories/zdi-11-161/
- https://seclists.org/bugtraq/2011/May/84
- https://www.cnvd.org.cn/flaw/show/CNVD-2011-1794
- https://cve.imfht.com/detail/CVE-2011-1849
- https://www.nsfocus.net/vulndb/16824
- https://fortiguard.fortinet.com/encyclopedia/ips/28906
- https://attackerkb.com/topics/1eHPPUKyKz/hp-imc-5-0-tftp-wrq-remote-code-execution-vulnerability
- https://www.nsfocus.net/index.php?act=sec_bug&type_id=&os=&keyword=&page=8016
---

# HP 3COM/H3C Intelligent Management Center tftpserver WRQ远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AqiXKbSpN56vzAVGQzDnH4XbRAnxnubGrM0P6fc-yBokTMy8uTT34BCVOqeyXV2jjcFvKPWqotC-tEoKJoe-VGFzrhWJLtlDvs6tEe71lcACAJmqPrmY9W-YCii9-5AcRvHKQ7k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Intelligent Management Center
- **收录日期**：2011-05-14
- **PoC 状态**：Not yet public

## 描述

H3C智能管理中心(H3C Intelligent Management Center，以下简称H3C iMC)是一款惠普公司发行的下一代业务智能管理平台。 HP H3C Intelligent Management Center中存在任意代码执行漏洞。此漏洞位于UDP端口69上默认监听的tftpserver组件，在处理WRQ opcode类型时，服务器允许任意文件创建，该服务器已配置为可截断或覆盖现有文件。远程攻击者可以利用该漏洞在SYSTEM用户级别下执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/16820
- https://www.zerodayinitiative.com/advisories/zdi-11-161/
- https://seclists.org/bugtraq/2011/May/84
- https://www.cnvd.org.cn/flaw/show/CNVD-2011-1794
- https://cve.imfht.com/detail/CVE-2011-1849
- https://www.nsfocus.net/vulndb/16824
- https://fortiguard.fortinet.com/encyclopedia/ips/28906
- https://attackerkb.com/topics/1eHPPUKyKz/hp-imc-5-0-tftp-wrq-remote-code-execution-vulnerability
- https://www.nsfocus.net/index.php?act=sec_bug&type_id=&os=&keyword=&page=8016
