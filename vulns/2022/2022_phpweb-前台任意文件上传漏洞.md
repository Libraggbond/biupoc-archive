---
title: Phpweb 前台任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: php
product: PHP
published: '2022-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/avb-Fg2qfhFS7QX9k6PINKj6D3g9ky5lpoE20F8hBv_n0kBwykEz502vpXXjJgFq13oYoUUbZED-CJWX5SyKVA
references:
- https://www.o2oxy.cn/2582.html
- https://blog.csdn.net/weixin_44508748/article/details/105671332
- https://github.com/jas502n/phpweb
- https://zone.ci/aliyun/ali_nonvd/259048.html
- https://avd.aliyun.com/detail?id=AVD-2023-1678770
- https://forum.90sec.com/t/topic/679
- https://forum.90sec.com/t/topic/775
- https://www.getmonero.us/down/www.0-sec.org/0day/Phpweb/Phpweb%20%E5%89%8D%E5%8F%B0getshell.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Phpweb/Phpweb%20%E5%89%8D%E5%8F%B0getshell/
---

# Phpweb 前台任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/avb-Fg2qfhFS7QX9k6PINKj6D3g9ky5lpoE20F8hBv_n0kBwykEz502vpXXjJgFq13oYoUUbZED-CJWX5SyKVA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：PHP
- **收录日期**：2022-04-26
- **PoC 状态**：Not yet public

## 描述

漏洞影响文件:/base/post.php /base/appfile.php /base/appplue.php /base/appborder.phpPhpweb<=2.0.35

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.o2oxy.cn/2582.html
- https://blog.csdn.net/weixin_44508748/article/details/105671332
- https://github.com/jas502n/phpweb
- https://zone.ci/aliyun/ali_nonvd/259048.html
- https://avd.aliyun.com/detail?id=AVD-2023-1678770
- https://forum.90sec.com/t/topic/679
- https://forum.90sec.com/t/topic/775
- https://www.getmonero.us/down/www.0-sec.org/0day/Phpweb/Phpweb%20%E5%89%8D%E5%8F%B0getshell.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Phpweb/Phpweb%20%E5%89%8D%E5%8F%B0getshell/
