---
title: WordPress Kognetiks Chatbot for WordPress <= 2.0.0 任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: wordpress
product: WordPress
published: '2025-11-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JR2rsfSO0ZIj2g-xJ4vIQ6Y-YmM71M-_EKej6z89_9M-8Cwsx6nEjIo4vrmHVb7Oa_0vFtaq-2ZW3xzmGqplr3MnUyRb8PaAiavRg6hgZw_dTIZQPzyaocLz23Hb_A
references:
- https://cve.imfht.com/detail/CVE-2024-32700
- https://avd.aliyun.com/detail?id=AVD-2024-32700
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/chatbot-chatgpt/kognetiks-chatbot-for-wordpress-200-unauthenticated-arbitrary-file-upload
- https://nvd.nist.gov/vuln/detail/CVE-2024-32700
- https://wpscan.com/vulnerability/57ade042-3d16-494e-91f9-6abde069f2bd/
- https://cve.imfht.com/poc_detail/a491a9a35ea6b5078e411668228f6309af8b5c3a
- https://www.ddpoc.com/DVB-2025-10347.html
- https://patchstack.com/database/vulnerability/chatbot-chatgpt/wordpress-kognetiks-chatbot-for-wordpress-plugin-2-0-0-arbitrary-file-upload-vulnerability
- https://hackhalt.com/threat/cve-2024-32700/
- https://cve.imfht.com/detail/CVE-2024-32700?lang=en
---

# WordPress Kognetiks Chatbot for WordPress <= 2.0.0 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JR2rsfSO0ZIj2g-xJ4vIQ6Y-YmM71M-_EKej6z89_9M-8Cwsx6nEjIo4vrmHVb7Oa_0vFtaq-2ZW3xzmGqplr3MnUyRb8PaAiavRg6hgZw_dTIZQPzyaocLz23Hb_A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：WordPress
- **收录日期**：2025-11-18
- **PoC 状态**：Not yet public

## 描述

适用于 WordPress 的 Kognetiks 聊天机器人插件在所有版本（包括 2.0.0版本）中，由于缺少文件类型验证，存在任意文件上传漏洞。这使得未经授权的攻击者能够在受影响网站的服务器上上传任意文件，从而可能实现远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2024-32700
- https://avd.aliyun.com/detail?id=AVD-2024-32700
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/chatbot-chatgpt/kognetiks-chatbot-for-wordpress-200-unauthenticated-arbitrary-file-upload
- https://nvd.nist.gov/vuln/detail/CVE-2024-32700
- https://wpscan.com/vulnerability/57ade042-3d16-494e-91f9-6abde069f2bd/
- https://cve.imfht.com/poc_detail/a491a9a35ea6b5078e411668228f6309af8b5c3a
- https://www.ddpoc.com/DVB-2025-10347.html
- https://patchstack.com/database/vulnerability/chatbot-chatgpt/wordpress-kognetiks-chatbot-for-wordpress-plugin-2-0-0-arbitrary-file-upload-vulnerability
- https://hackhalt.com/threat/cve-2024-32700/
- https://cve.imfht.com/detail/CVE-2024-32700?lang=en
