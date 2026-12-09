---
title: WordPress Core 4.6 mail函数远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: wordpress
product: WordPress
published: '2016-12-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lIcKnQEpZL2jpY9aI_uq59_m3BqOEisJWeDwYQNzdrIBH0WKoLB6L8d0iJ_Ct6VXLcrX981ZHpICLSAWG0iTtlqto_vTQTGBbbI2DGHBLJg
references:
- https://yaofeifly.github.io/2017/06/26/wordpress/
- https://blog.csdn.net/csacs/article/details/86776080
- https://zone.ci/aliyun/ali_highrisk/12390.html
- https://www.anquanke.com/post/id/86022
- https://zhuanlan.zhihu.com/p/42243543
- https://www.cnblogs.com/ssooking/p/8893264.html
- https://github.com/liusec/WP-CVE-2016-10033
- https://exploitbox.io/vuln/WordPress-Exploit-4-6-RCE-CODE-EXEC-CVE-2016-10033.html
- https://www.exploit-db.com/exploits/42024
- https://legalhackers.com/advisories/PHPMailer-Exploit-Remote-Code-Exec-CVE-2016-10033-Vuln.html
---

# WordPress Core 4.6 mail函数远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lIcKnQEpZL2jpY9aI_uq59_m3BqOEisJWeDwYQNzdrIBH0WKoLB6L8d0iJ_Ct6VXLcrX981ZHpICLSAWG0iTtlqto_vTQTGBbbI2DGHBLJg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：WordPress
- **收录日期**：2016-12-31
- **PoC 状态**：Not yet public

## 描述

PHPMailer是一个用于发送电子邮件的PHP函数包。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://yaofeifly.github.io/2017/06/26/wordpress/
- https://blog.csdn.net/csacs/article/details/86776080
- https://zone.ci/aliyun/ali_highrisk/12390.html
- https://www.anquanke.com/post/id/86022
- https://zhuanlan.zhihu.com/p/42243543
- https://www.cnblogs.com/ssooking/p/8893264.html
- https://github.com/liusec/WP-CVE-2016-10033
- https://exploitbox.io/vuln/WordPress-Exploit-4-6-RCE-CODE-EXEC-CVE-2016-10033.html
- https://www.exploit-db.com/exploits/42024
- https://legalhackers.com/advisories/PHPMailer-Exploit-Remote-Code-Exec-CVE-2016-10033-Vuln.html
