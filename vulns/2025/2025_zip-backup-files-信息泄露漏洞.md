---
title: zip-backup-files 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: ''
product: Zip Backup Files
published: '2025-06-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HhqqYM7EN-moVJAV8Rnt0Lu7kzVMpMgMhp0H64u7kgUsjV5JfjrZKsGv66nUbA__JWmRswiCj_iZMRzCTZs
references:
- https://blog.pillar.fun/2020/03/02/%E5%A4%87%E4%BB%BD%E6%96%87%E4%BB%B6%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/qiushuo/p/17454530.html
- https://blog.csdn.net/carrot/article/details/153320176
- https://www.cnblogs.com/M4ny1u/p/13972246.html
- https://cloud.tencent.com/developer/article/1969038
- https://turinggu.github.io/2019/01/26/Information-leakage/
- https://wiki.wgpsec.org/knowledge/web/infoleak.html
- https://portswigger.net/web-security/information-disclosure/exploiting/lab-infoleak-via-backup-files
- https://medium.com/@AhmadSopyan/information-disclosure-part-3-source-code-disclosure-via-backup-files-ce26138745c7
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/backup-file-disclosure
- https://docs.stackhawk.com/vulnerabilities/10095/
- https://blog.csdn.net/yolo5detector/article/details/155287318
---

# zip-backup-files 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HhqqYM7EN-moVJAV8Rnt0Lu7kzVMpMgMhp0H64u7kgUsjV5JfjrZKsGv66nUbA__JWmRswiCj_iZMRzCTZs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：Zip Backup Files
- **收录日期**：2025-06-20
- **PoC 状态**：Not yet public

## 描述

压缩包备份文件泄露漏洞可能导致攻击者从备份文件中检索敏感信息，从而引发进一步的攻击，包括数据库泄露等。攻击者可以通过访问未受保护的备份文件获取敏感数据，严重威胁系统安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.pillar.fun/2020/03/02/%E5%A4%87%E4%BB%BD%E6%96%87%E4%BB%B6%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/qiushuo/p/17454530.html
- https://blog.csdn.net/carrot/article/details/153320176
- https://www.cnblogs.com/M4ny1u/p/13972246.html
- https://cloud.tencent.com/developer/article/1969038
- https://turinggu.github.io/2019/01/26/Information-leakage/
- https://wiki.wgpsec.org/knowledge/web/infoleak.html
- https://portswigger.net/web-security/information-disclosure/exploiting/lab-infoleak-via-backup-files
- https://medium.com/@AhmadSopyan/information-disclosure-part-3-source-code-disclosure-via-backup-files-ce26138745c7
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/backup-file-disclosure
- https://docs.stackhawk.com/vulnerabilities/10095/
- https://blog.csdn.net/yolo5detector/article/details/155287318
