---
title: NUUO摄像头 /upload.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: NUUO
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oxtY2m_7x5AZelTOupmxtt1asBabJG_CwbudyG3f3bbLBNze1On1VuEI9fM7FZUoVZttorI8XJd0H9HbDObsjNOiGCLfm0M
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NUUO/NUUO%E7%BD%91%E7%BB%9C%E8%A7%86%E9%A2%91%E5%BD%95%E5%83%8F%E6%9C%BAupload.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2022-3931.html
- https://www.exploit-db.com/exploits/44794
- https://www.yingjikeji.cn/sys-nd/670.html
- https://nvd.nist.gov/vuln/detail/cve-2018-11523
- https://www.cnblogs.com/0neOr2eR0/p/18726215
- https://mrxn.net/jswz/nuuo-handle_site_config-rce.html
---

# NUUO摄像头 /upload.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oxtY2m_7x5AZelTOupmxtt1asBabJG_CwbudyG3f3bbLBNze1On1VuEI9fM7FZUoVZttorI8XJd0H9HbDObsjNOiGCLfm0M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：NUUO
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

NUUO网络视频录像机是NUUO lnc.生产的一种专业视频监控设备，它广泛应用于零售、交通、教育、政府和银行等多个领域。能够同时管理多个!P摄像头，实现视频录制、存储、回放及远程监控等功能。它采用先进的视频处理技术，提供高清、流畅的视频画面，满足各种复杂环境下的监控需求。NUUO网络视频录像机 upload.php 存在任意文件上传漏洞，未经身份验证远程攻击者可利用该漏洞代码执行，写入WebShel,进一步控制服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NUUO/NUUO%E7%BD%91%E7%BB%9C%E8%A7%86%E9%A2%91%E5%BD%95%E5%83%8F%E6%9C%BAupload.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2022-3931.html
- https://www.exploit-db.com/exploits/44794
- https://www.yingjikeji.cn/sys-nd/670.html
- https://nvd.nist.gov/vuln/detail/cve-2018-11523
- https://www.cnblogs.com/0neOr2eR0/p/18726215
- https://mrxn.net/jswz/nuuo-handle_site_config-rce.html
