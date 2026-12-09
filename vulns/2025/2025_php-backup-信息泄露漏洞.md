---
title: PHP backup 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: ''
product: PHP backup
published: '2025-06-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/n8u8JmtVQ0ezt02Dq6ciPW6tRGzlDqMgOeE2JfuAcZ62qqlgsTLGSyF6Hh9TdDYE4e2hS9brO9o
references:
- https://blog.csdn.net/wasm7browser/article/details/153614817
- https://www.cnblogs.com/qiushuo/p/17454530.html
- https://turinggu.github.io/2019/01/26/Information-leakage/
- https://wiki.wgpsec.org/knowledge/web/infoleak.html
- https://www.tenablecloud.cn/plugins/nessus/14356
- https://blog.csdn.net/2401_82760239/article/details/137460373
- https://blog.pillar.fun/2020/03/02/%E5%A4%87%E4%BB%BD%E6%96%87%E4%BB%B6%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E/
- https://cloud.tencent.com/developer/article/2389119
- https://oopsdc.com/post/%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2/
- https://www.cnblogs.com/M4ny1u/p/13972246.html
- https://www.linuxidc.com/Linux/2014-11/109678.htm
- https://nvd.nist.gov/vuln/detail/CVE-2025-69200
- https://portswigger.net/web-security/information-disclosure/exploiting
- https://www.exploit-db.com/exploits/24384
- https://www.acunetix.com/blog/web-security-zone/how-to-stop-backup-leaking-sensitive-information/
---

# PHP backup 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n8u8JmtVQ0ezt02Dq6ciPW6tRGzlDqMgOeE2JfuAcZ62qqlgsTLGSyF6Hh9TdDYE4e2hS9brO9o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：PHP backup
- **收录日期**：2025-06-20
- **PoC 状态**：Not yet public

## 描述

此漏洞通过可访问的备份文件暴露敏感的PHP源代码。攻击者通过访问具有常见备份扩展名（如.bak、.swp等）的文件，可获取包含数据库凭证、服务器设置和其他关键信息的配置文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/wasm7browser/article/details/153614817
- https://www.cnblogs.com/qiushuo/p/17454530.html
- https://turinggu.github.io/2019/01/26/Information-leakage/
- https://wiki.wgpsec.org/knowledge/web/infoleak.html
- https://www.tenablecloud.cn/plugins/nessus/14356
- https://blog.csdn.net/2401_82760239/article/details/137460373
- https://blog.pillar.fun/2020/03/02/%E5%A4%87%E4%BB%BD%E6%96%87%E4%BB%B6%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E/
- https://cloud.tencent.com/developer/article/2389119
- https://oopsdc.com/post/%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2/
- https://www.cnblogs.com/M4ny1u/p/13972246.html
- https://www.linuxidc.com/Linux/2014-11/109678.htm
- https://nvd.nist.gov/vuln/detail/CVE-2025-69200
- https://portswigger.net/web-security/information-disclosure/exploiting
- https://www.exploit-db.com/exploits/24384
- https://www.acunetix.com/blog/web-security-zone/how-to-stop-backup-leaking-sensitive-information/
