---
title: 锐捷-EWEB /system_pi/timeout.php 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 锐捷
product: 锐捷EWEB
published: '2025-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7P-BtN5toBtoYQ5Bv-R7QONvhfF00RrcqSO4yvIoDXuhGXHmf1YsKGmXHbAN61NSOVYW72_GI47lWRqrwa5wMgUCCmmtF-OTcPcRcbzYIX4
references:
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-fileread.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E8%B7%AF%E7%94%B1%E5%99%A8/%E9%94%90%E6%8D%B7EWEB%E8%B7%AF%E7%94%B1%E5%99%A8timeout.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-rce.html
- https://cn-sec.com/archives/4354208.html
- https://www.ruijie.com.cn/gy/xw-aqtg/87328
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-patchsyslog-rce.html
---

# 锐捷-EWEB /system_pi/timeout.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7P-BtN5toBtoYQ5Bv-R7QONvhfF00RrcqSO4yvIoDXuhGXHmf1YsKGmXHbAN61NSOVYW72_GI47lWRqrwa5wMgUCCmmtF-OTcPcRcbzYIX4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：锐捷EWEB
- **收录日期**：2025-04-01
- **PoC 状态**：Not yet public

## 描述

锐捷网管系统是由北京锐捷数据时代科技有限公司开发的新一代基于云的网络管理软件，以“数据时代创新网管与信息安全”为口号，定位于终端安全、IT运营及企业服务化管理统一解决方案。系统的 /system_pi/timeout.php 接口存在文件读取漏洞，攻击者可以利用该漏洞读取设备上的任意文件内容，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-fileread.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E8%B7%AF%E7%94%B1%E5%99%A8/%E9%94%90%E6%8D%B7EWEB%E8%B7%AF%E7%94%B1%E5%99%A8timeout.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-rce.html
- https://cn-sec.com/archives/4354208.html
- https://www.ruijie.com.cn/gy/xw-aqtg/87328
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-patchsyslog-rce.html
