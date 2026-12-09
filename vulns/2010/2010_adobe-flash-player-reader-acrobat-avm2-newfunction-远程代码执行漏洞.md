---
title: Adobe Flash Player/Reader/Acrobat AVM2 'newfunction()'远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: adobe
product: Adobe Flash Player
published: '2010-06-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TCJJOVIP3vSvjwTNqMF3ZckHWFM1t4Vy7RJdn0HDkh4jmpP_jfiLr17qwU7Z_el56K0n7LP9tbjjw8bB5GabIrOBKmmoObP8FtXhcp6UlcVNc7hQGv_D3u_TuwJdbHw7iyOBYirIvw
references:
- https://www.kb.cert.org/vuls/id/486225
- https://www.cvedetails.com/cve/CVE-2010-1297/
- https://nvd.nist.gov/vuln/detail/CVE-2010-1297
- https://vigilance.fr/vulnerability/Adobe-Flash-Reader-code-execution-via-AVM2-9686
- https://cve.imfht.com/detail/CVE-2010-1297?lang=en
- https://www.coresecurity.com/core-labs/exploits?title=MS06-018&page=56
- https://www.greyhathacker.net/?m=201006
---

# Adobe Flash Player/Reader/Acrobat AVM2 'newfunction()'远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TCJJOVIP3vSvjwTNqMF3ZckHWFM1t4Vy7RJdn0HDkh4jmpP_jfiLr17qwU7Z_el56K0n7LP9tbjjw8bB5GabIrOBKmmoObP8FtXhcp6UlcVNc7hQGv_D3u_TuwJdbHw7iyOBYirIvw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Adobe Flash Player
- **收录日期**：2010-06-09
- **PoC 状态**：Not yet public

## 描述

Adobe Flash Player是美国奥多比（Adobe）公司的一款跨平台、基于浏览器的多媒体播放器产品。该产品支持跨屏幕和浏览器查看应用程序、内容和视频。Adobe Reader和Acrobat都是美国奥多比（Adobe）公司的产品。Adobe Reader是一款免费的PDF文件阅读器，Acrobat是一款PDF文件编辑和转换工具。 Adobe Flash Player 9.0.277.0之前版本和10.1.53.64之前的10.x版本，Adobe AIR 2.0.2.12610之前版本，以及基于Windows和Mac OS X的Adobe Reader和Acrobat 9.3.3之前的9.x版本，8.2.3之前的8.x版本支持ActionScript 3，由ActionScript Virtual Machine 2(AVM2)执行。AVM2将ActionScript Bytecode(ABC)用作输入，并实时编译到处理器特定的指令中。由于AVM2在处理newfunction()调用时错误地计算了指针位置且之后使用该指针获得对象引用，这可能导致执行内存中受控的数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.kb.cert.org/vuls/id/486225
- https://www.cvedetails.com/cve/CVE-2010-1297/
- https://nvd.nist.gov/vuln/detail/CVE-2010-1297
- https://vigilance.fr/vulnerability/Adobe-Flash-Reader-code-execution-via-AVM2-9686
- https://cve.imfht.com/detail/CVE-2010-1297?lang=en
- https://www.coresecurity.com/core-labs/exploits?title=MS06-018&page=56
- https://www.greyhathacker.net/?m=201006
