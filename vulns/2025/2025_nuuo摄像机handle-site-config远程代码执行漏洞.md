---
title: NUUO摄像机handle_site_config远程代码执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: NUUO摄像机
published: '2025-02-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3gN9Ax7CrcxpUJwhfm5BRMQ1_TYSO2HFbUQj1IRg7Smuo2hfOiOQT5RMROm3SVrj5ZS4k9bCYu1o8ZD5kfC5paCwmL9ZMIulQ-ZB_A_kwO4xuw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NUUO/NUUO%E6%91%84%E5%83%8F%E6%9C%BAhandle_site_config%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/nuuo-handle_site_config-rce.html
- https://ddpoc.com/DVB-2025-8826.html
- https://www.cnblogs.com/0neOr2eR0/p/18726215
- https://www.sentinelone.com/vulnerability-database/cve-2025-1338/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NUUO/NUUO%E6%91%84%E5%83%8F%E6%9C%BAhandle_config.php%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://nvd.nist.gov/vuln/detail/CVE-2025-1338
- https://www.cvedetails.com/cve/CVE-2025-1338/
- https://github.com/advisories/GHSA-vw58-vgp6-39qx
- https://cn-sec.com/archives/5073315.html
---

# NUUO摄像机handle_site_config远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3gN9Ax7CrcxpUJwhfm5BRMQ1_TYSO2HFbUQj1IRg7Smuo2hfOiOQT5RMROm3SVrj5ZS4k9bCYu1o8ZD5kfC5paCwmL9ZMIulQ-ZB_A_kwO4xuw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：NUUO摄像机
- **收录日期**：2025-02-21
- **PoC 状态**：Not yet public

## 描述

NUUO摄像头是中国台湾NUUO公司旗下的一款网络视频记录器，NUUO摄像头handle_site_config.php存在未授权命令执行漏洞，攻击者可以获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NUUO/NUUO%E6%91%84%E5%83%8F%E6%9C%BAhandle_site_config%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/nuuo-handle_site_config-rce.html
- https://ddpoc.com/DVB-2025-8826.html
- https://www.cnblogs.com/0neOr2eR0/p/18726215
- https://www.sentinelone.com/vulnerability-database/cve-2025-1338/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NUUO/NUUO%E6%91%84%E5%83%8F%E6%9C%BAhandle_config.php%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://nvd.nist.gov/vuln/detail/CVE-2025-1338
- https://www.cvedetails.com/cve/CVE-2025-1338/
- https://github.com/advisories/GHSA-vw58-vgp6-39qx
- https://cn-sec.com/archives/5073315.html
