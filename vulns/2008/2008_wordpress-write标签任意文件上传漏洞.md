---
title: WordPress Write标签任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: wordpress
product: WordPress
published: '2008-05-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RF4xVG8i0xe0uQTcxi7soNPgSZkeglJJKhNSio1sjV7hlxrZXQlJtVBh9nPGkkCXjEKRgWngGnhja83ovp0xg23_5SRQMy5v
references:
- https://cve.imfht.com/detail/CVE-2008-2392
- https://zone.ci/e/tags/index.php?page=4&tagname=%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E&line=25&tempid=11
- http://www.windows7en.com/safe/3790.html
- https://cve.imfht.com/detail/CVE-2008-2392?lang=en
- https://vulners.com/search/tags/write%E6%A0%87%E7%AD%BE
---

# WordPress Write标签任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RF4xVG8i0xe0uQTcxi7soNPgSZkeglJJKhNSio1sjV7hlxrZXQlJtVBh9nPGkkCXjEKRgWngGnhja83ovp0xg23_5SRQMy5v) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：WordPress
- **收录日期**：2008-05-21
- **PoC 状态**：Not yet public

## 描述

WordPress是一款免费的论坛Blog系统。 WordPress的实现上存在输入验证漏洞，有管理员权限的远程攻击者可能利用此漏洞在服务器上执行任意命令。 当用户以管理器身份登录到WordPress后，就可以通过Write标签张贴标题、内容和上传文件。在Upload部分，用户可以向系统上传r57、c99等PHP脚本，所上传的脚本会出现在http://[target]/wp-content/uploads/[year]/[month]/file.php 。如果无法上传PHP脚本的话，会出现"File type does not meet security guidelines. Try another"出错提示。这时在plugins标签页中选择一些插件编辑，将r57/c99 PHP脚本添加到插件编辑部分。编辑完成后回到Plugins标签页并点击Active plugins，就可以执行所注入的SHELL。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2008-2392
- https://zone.ci/e/tags/index.php?page=4&tagname=%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E&line=25&tempid=11
- http://www.windows7en.com/safe/3790.html
- https://cve.imfht.com/detail/CVE-2008-2392?lang=en
- https://vulners.com/search/tags/write%E6%A0%87%E7%AD%BE
