---
title: PHPOK 任意文件上传漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: php
product: PHP
published: '2018-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ghXTKxJ_dS8sD5IVGgFsDQ7emB27QBogEeX9Ys2TxV3PnI5OIT5__g5HsQrFwnOGo99SUXK-M7dv
references:
- https://www.cnblogs.com/mushangqiujin/p/18523242
- https://blog.csdn.net/weixin_42582241/article/details/104593164
- https://www.yxlink.com/index_safetyresearch_read_id_107.html
- https://zhuanlan.zhihu.com/p/616278574
- https://nvd.nist.gov/vuln/detail/CVE-2018-12491
- https://avd.aliyun.com/detail?id=AVD-2021-34076
- https://bugs.leavesongs.com/php/phpok%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0getshell%EF%BC%88%E5%AE%98%E7%BD%91%E5%B7%B2shell%EF%BC%89/
- https://cloud.tencent.com/developer/article/1587015
- https://www.hantaosec.com/3554.html
- https://vulners.com/seebug/SSV:97155
- https://avd.aliyun.com/detail?id=AVD-2023-33601
- https://nvd.nist.gov/vuln/detail/CVE-2023-33601
---

# PHPOK 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ghXTKxJ_dS8sD5IVGgFsDQ7emB27QBogEeX9Ys2TxV3PnI5OIT5__g5HsQrFwnOGo99SUXK-M7dv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2018-06-16
- **PoC 状态**：Not yet public

## 描述

PHPOK是一套支持扩展的企业建站系统。 PHPOK 4.9.032版本中的framework/admin/modulec_control.php文件的‘import_f’函数存在任意文件上传漏洞。攻击者可利用该漏洞上传任意的zip文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/mushangqiujin/p/18523242
- https://blog.csdn.net/weixin_42582241/article/details/104593164
- https://www.yxlink.com/index_safetyresearch_read_id_107.html
- https://zhuanlan.zhihu.com/p/616278574
- https://nvd.nist.gov/vuln/detail/CVE-2018-12491
- https://avd.aliyun.com/detail?id=AVD-2021-34076
- https://bugs.leavesongs.com/php/phpok%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0getshell%EF%BC%88%E5%AE%98%E7%BD%91%E5%B7%B2shell%EF%BC%89/
- https://cloud.tencent.com/developer/article/1587015
- https://www.hantaosec.com/3554.html
- https://vulners.com/seebug/SSV:97155
- https://avd.aliyun.com/detail?id=AVD-2023-33601
- https://nvd.nist.gov/vuln/detail/CVE-2023-33601
