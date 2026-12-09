---
title: WordPress Plugin Wp-FileManager 'ajaxfilemanager.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: wordpress
product: WordPress
published: '2008-01-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/95IWhrAYvussDGtluO8DFR_9yJtWcoVLeVRvGaDM1Juu8rE0juVZQOm6naa3eW1JdQN7wVk5oFAoOYeMplpYjq-ZnSoyOwWkamM1Ev627axERb9VKh4hZy_w0EMzBQuRcz7j
references:
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-wp-filemanager-ajaxfilemanager-php-arbitrary-file-upload-1-2/
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-wp-filemanager-ajaxfilemanager-php-arbitrary-file-upload-1-2
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2008-0222
- https://www.exploit-db.com/exploits/4844/
- https://developer.aliyun.com/article/1333006
- https://blog.csdn.net/Dokii_i/article/details/135846490
- https://zhuanlan.zhihu.com/p/333455724
- https://nic.seu.edu.cn/info/1047/1395.htm
- https://www.anquanke.com/post/id/216990
- https://nvd.nist.gov/vuln/detail/CVE-2020-25213
---

# WordPress Plugin Wp-FileManager 'ajaxfilemanager.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/95IWhrAYvussDGtluO8DFR_9yJtWcoVLeVRvGaDM1Juu8rE0juVZQOm6naa3eW1JdQN7wVk5oFAoOYeMplpYjq-ZnSoyOwWkamM1Ev627axERb9VKh4hZy_w0EMzBQuRcz7j) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：WordPress
- **收录日期**：2008-01-11
- **PoC 状态**：Not yet public

## 描述

Wp-FileManager 1.2 plugin for WordPress下的ajaxfilemanager.php中存在无限制文件上传漏洞。远程攻击者借助未明的向量，上传和执行任意的PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-wp-filemanager-ajaxfilemanager-php-arbitrary-file-upload-1-2/
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-wp-filemanager-ajaxfilemanager-php-arbitrary-file-upload-1-2
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2008-0222
- https://www.exploit-db.com/exploits/4844/
- https://developer.aliyun.com/article/1333006
- https://blog.csdn.net/Dokii_i/article/details/135846490
- https://zhuanlan.zhihu.com/p/333455724
- https://nic.seu.edu.cn/info/1047/1395.htm
- https://www.anquanke.com/post/id/216990
- https://nvd.nist.gov/vuln/detail/CVE-2020-25213
