---
title: WordPress Elementor Page Builder 插件 / 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: wordpress
product: WordPress Elementor Page Builder
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kOKb27q2Wc5EQligmqz-Xcn7f3nefPYZqQnj1kZ53O-PDgy96Pl0oVpB7yvH7yfaG2AIa3CAxyXakwdQQt09q3iMfe2bWKJ_VzGdTc22lv6tksBdRQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/WordPress/WordPress%E6%8F%92%E4%BB%B6ElementorPageBuilder%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E(CVE-2024-9935).md
- https://cve.imfht.com/detail/CVE-2024-9935
- https://www.ddpoc.com/DVB-2024-8554.html
- https://cn-sec.com/archives/3561156.html
- https://cn-sec.com/archives/3469464.html
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/elementor/elementor-3302-authenticated-administrator-arbitrary-file-read-via-image-import
- https://nvd.nist.gov/vuln/detail/CVE-2025-8081
- https://wpscan.com/vulnerability/87fd0b78-c0e8-43a8-8b52-bd7a294a96e0/
- https://github.com/LyesH4ck/CVE-2025-8081-Elementor
---

# WordPress Elementor Page Builder 插件 / 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kOKb27q2Wc5EQligmqz-Xcn7f3nefPYZqQnj1kZ53O-PDgy96Pl0oVpB7yvH7yfaG2AIa3CAxyXakwdQQt09q3iMfe2bWKJ_VzGdTc22lv6tksBdRQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：WordPress Elementor Page Builder
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

WordPress Elementor Page Builder 插件 / 存在任意文件读取漏洞，攻击者可构造恶意请求读取系统敏感文件。通过响应内容可见已成功读取数据库配置文件，泄露了数据库类型、地址、库名、账号密码等核心信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/WordPress/WordPress%E6%8F%92%E4%BB%B6ElementorPageBuilder%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E(CVE-2024-9935).md
- https://cve.imfht.com/detail/CVE-2024-9935
- https://www.ddpoc.com/DVB-2024-8554.html
- https://cn-sec.com/archives/3561156.html
- https://cn-sec.com/archives/3469464.html
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/elementor/elementor-3302-authenticated-administrator-arbitrary-file-read-via-image-import
- https://nvd.nist.gov/vuln/detail/CVE-2025-8081
- https://wpscan.com/vulnerability/87fd0b78-c0e8-43a8-8b52-bd7a294a96e0/
- https://github.com/LyesH4ck/CVE-2025-8081-Elementor
