---
title: 锐捷-EWEB /system_pi/timeout.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 锐捷
product: 锐捷EWEB
published: '2025-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wPDP2jpqWaNA-WNe_px6ZE2g9Frzi4ya6M-rCtn4vZbs9nl_ciTlN56Ea_lB8vMwkyAEU_roevt9V73CbOyA208F3OjuXUTejjoJZ165NcM
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E8%B7%AF%E7%94%B1%E5%99%A8/%E9%94%90%E6%8D%B7EWEB%E8%B7%AF%E7%94%B1%E5%99%A8timeout.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-rce.html
- https://cn-sec.com/archives/3989307.html
- https://www.gm7.org/archives/12846
---

# 锐捷-EWEB /system_pi/timeout.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wPDP2jpqWaNA-WNe_px6ZE2g9Frzi4ya6M-rCtn4vZbs9nl_ciTlN56Ea_lB8vMwkyAEU_roevt9V73CbOyA208F3OjuXUTejjoJZ165NcM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：锐捷EWEB
- **收录日期**：2025-03-21
- **PoC 状态**：Not yet public

## 描述

锐捷网管系统是由北京锐捷数据时代科技有限公司开发的新一代基于云的网络管理软件，以“数据时代创新网管与信息安全”为口号，定位于终端安全、IT运营及企业服务化管理统一解决方案.。锐捷网管系统timeout.php存在任意文件上传漏洞，攻击者可利用该漏洞写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E8%B7%AF%E7%94%B1%E5%99%A8/%E9%94%90%E6%8D%B7EWEB%E8%B7%AF%E7%94%B1%E5%99%A8timeout.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-rce.html
- https://cn-sec.com/archives/3989307.html
- https://www.gm7.org/archives/12846
