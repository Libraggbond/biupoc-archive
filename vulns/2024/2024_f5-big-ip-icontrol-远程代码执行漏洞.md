---
title: F5 BIG-IP iControl 远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: f5
product: F5 BIG-IP iControl
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kSAIgB0H9vfiK02HZYXVLSFg1T-OwZKKheztoBPpUruj-1m9hJ9Tr-gHAwAoiRsWWvazJ3T-0wy9nOwHTuCxHJc8vLO_Xg
references:
- https://my.f5.com/manage/s/article/K23605346
- https://www.picussecurity.com/resource/cve-2022-1388-f5-big-ip-vulnerability-exploit
- https://avd.aliyun.com/detail?id=AVD-2022-1388
- https://www.rapid7.com/db/modules/exploit/linux/http/f5_icontrol_rce/
- https://blog.nsfocus.net/f5-big-ip-icontrol-soapcve-2023-22374/
- https://arcticwolf.com/resources/blog/f5-big-ip-rce-vulnerability-actively-exploited-in-the-wild/
- https://unit42.paloaltonetworks.com/cve-2022-1388/
- https://my.f5.com/manage/s/article/K000137522
- https://www.coresecurity.com/core-labs/exploits/f5-big-ip-icontrol-rest-api-remote-code-execution-exploit
- https://my.f5.com/manage/s/article/K000148587
---

# F5 BIG-IP iControl 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kSAIgB0H9vfiK02HZYXVLSFg1T-OwZKKheztoBPpUruj-1m9hJ9Tr-gHAwAoiRsWWvazJ3T-0wy9nOwHTuCxHJc8vLO_Xg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：F5 BIG-IP iControl
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

F5 BIG-IP iControl存在远程代码执行漏洞。该漏洞是由于缺乏验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://my.f5.com/manage/s/article/K23605346
- https://www.picussecurity.com/resource/cve-2022-1388-f5-big-ip-vulnerability-exploit
- https://avd.aliyun.com/detail?id=AVD-2022-1388
- https://www.rapid7.com/db/modules/exploit/linux/http/f5_icontrol_rce/
- https://blog.nsfocus.net/f5-big-ip-icontrol-soapcve-2023-22374/
- https://arcticwolf.com/resources/blog/f5-big-ip-rce-vulnerability-actively-exploited-in-the-wild/
- https://unit42.paloaltonetworks.com/cve-2022-1388/
- https://my.f5.com/manage/s/article/K000137522
- https://www.coresecurity.com/core-labs/exploits/f5-big-ip-icontrol-rest-api-remote-code-execution-exploit
- https://my.f5.com/manage/s/article/K000148587
