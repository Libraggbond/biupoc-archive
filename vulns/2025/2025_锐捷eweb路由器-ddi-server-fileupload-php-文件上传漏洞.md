---
title: 锐捷EWEB路由器 /ddi/server/fileupload.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 锐捷
product: 锐捷EWEB路由器
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9pY3gHS80iVesa9R78-6EkeVMv30NUwxk52Gf4WvIII0FbtEt-E6SwrCyjfVhQZKUFgDUrBLfFTzSS3B-cKq4VNyWRe4wxRL06W9GLjAIHEaw1hhkqu4zzzWtjg
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E9%94%90%E6%8D%B7-NBR-%E8%B7%AF%E7%94%B1%E5%99%A8-fileupload.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ctfiot.com/133008.html
- https://peiqi.wgpsec.org/wiki/iot/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%20NBR%20%E8%B7%AF%E7%94%B1%E5%99%A8%20fileupload.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://nvd.nist.gov/vuln/detail/CVE-2023-7330
- https://github.com/advisories/GHSA-m5qv-5372-fh5j
- https://rfk0z.github.io/posts/Ruijie-NBR-router-fileupload-php-arbitrary-file-upload-vulnerability/
- https://www.vulncheck.com/advisories/ruijie-networks-nbr-routers-unauthenticated-arbitrary-file-upload-via-fileuploadphp
- https://www.cnblogs.com/Domren/articles/19093295
- https://stack.chaitin.com/vuldb/detail/f7763f93-6012-4d79-a9ab-4f2c534245f3
- https://www.ddpoc.com/DVB-2021-2827.html
---

# 锐捷EWEB路由器 /ddi/server/fileupload.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9pY3gHS80iVesa9R78-6EkeVMv30NUwxk52Gf4WvIII0FbtEt-E6SwrCyjfVhQZKUFgDUrBLfFTzSS3B-cKq4VNyWRe4wxRL06W9GLjAIHEaw1hhkqu4zzzWtjg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：锐捷EWEB路由器
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

锐捷EWEB路由器 fileupload.php 存在任意文件上传漏洞，未经身份验证远程攻击者可利用该漏洞代码执行，写入WebShell,进一步控制服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E9%94%90%E6%8D%B7-NBR-%E8%B7%AF%E7%94%B1%E5%99%A8-fileupload.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ctfiot.com/133008.html
- https://peiqi.wgpsec.org/wiki/iot/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%20NBR%20%E8%B7%AF%E7%94%B1%E5%99%A8%20fileupload.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://nvd.nist.gov/vuln/detail/CVE-2023-7330
- https://github.com/advisories/GHSA-m5qv-5372-fh5j
- https://rfk0z.github.io/posts/Ruijie-NBR-router-fileupload-php-arbitrary-file-upload-vulnerability/
- https://www.vulncheck.com/advisories/ruijie-networks-nbr-routers-unauthenticated-arbitrary-file-upload-via-fileuploadphp
- https://www.cnblogs.com/Domren/articles/19093295
- https://stack.chaitin.com/vuldb/detail/f7763f93-6012-4d79-a9ab-4f2c534245f3
- https://www.ddpoc.com/DVB-2021-2827.html
