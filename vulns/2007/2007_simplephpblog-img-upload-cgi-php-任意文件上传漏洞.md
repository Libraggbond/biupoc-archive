---
title: SimplePHPBlog img_upload_cgi.php 任意文件上传漏洞
cve: ''
severity: 高危
type: 不安全的配置
vendor: php
product: PHP
published: '2007-09-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/e0OLjBftiCb_F5ZfaBK3LoAMygVkhr4dW30acrIysuanSBsXcMMb-Rrwn5PUnBoQIp4b0JT7ssYer4_WGWtVv4YfKeYpJ4fG5T0sjD8fvvoZM_X7
references:
- https://nvd.nist.gov/vuln/detail/CVE-2007-5071
- https://www.exploit-db.com/exploits/16883
- https://www.rapid7.com/db/modules/exploit/unix/webapp/sphpblog_file_upload/
- https://vulners.com/securityvulns/SECURITYVULNS:DOC:18038
- https://www.ptt.cc/bbs/Bugtraq/M.1190303928.A.html
- https://github.com/Asim-QAZi/RCE-Simplephpblog-biggiedroid
- https://cve.akaoma.com/cve-2007-5071
- https://www.ikkisoft.com/stuff/SN-2007-03.txt
- https://www.cisa.gov/news-events/bulletins/sb07-274
---

# SimplePHPBlog img_upload_cgi.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e0OLjBftiCb_F5ZfaBK3LoAMygVkhr4dW30acrIysuanSBsXcMMb-Rrwn5PUnBoQIp4b0JT7ssYer4_WGWtVv4YfKeYpJ4fG5T0sjD8fvvoZM_X7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：不安全的配置
- **影响产品**：PHP
- **收录日期**：2007-09-25
- **PoC 状态**：Not yet public

## 描述

Simple PHP Blog中的upload_img_cgi.php存在不完全黑名单漏洞，远程攻击者可以上载危险文件和执行任意代码,例如一个以.htaccess或.php结尾的文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2007-5071
- https://www.exploit-db.com/exploits/16883
- https://www.rapid7.com/db/modules/exploit/unix/webapp/sphpblog_file_upload/
- https://vulners.com/securityvulns/SECURITYVULNS:DOC:18038
- https://www.ptt.cc/bbs/Bugtraq/M.1190303928.A.html
- https://github.com/Asim-QAZi/RCE-Simplephpblog-biggiedroid
- https://cve.akaoma.com/cve-2007-5071
- https://www.ikkisoft.com/stuff/SN-2007-03.txt
- https://www.cisa.gov/news-events/bulletins/sb07-274
