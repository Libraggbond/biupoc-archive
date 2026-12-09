---
title: Likeshop FormImage 任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: SHOP++
published: '2024-01-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jonNGO2oNenXiltsqw1Dp-u8lqxh2KcJu_dAlhg-TdHHwg0VMJF6eHqUhzh-cnD-jRBb8TlskOTcGUL9Qrkwbg348NcXDw
references:
- https://stack.chaitin.com/techblog/detail/278
- https://m.freebuf.com/articles/web/389841.html
- https://www.lmboke.com/archives/likeshopren-yi-wen-jian-shang-chuan-lou-dong-cve-2024-0352
- https://cn-sec.com/archives/2399145.html
- https://blog.csdn.net/shelter1234567/article/details/135918508
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Likeshop/Likeshop-formimage%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://cn-sec.com/archives/2402015.html
- https://blog.csdn.net/maxiluo/article/details/135865768
- https://vuldb.com/zh/?id.250120
- https://cn-sec.com/archives/2398446.html
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=34541
- https://pentest-tools.com/vulnerabilities-exploits/likeshop-25720210311-arbitrary-file-upload_22452
- https://www.sentinelone.com/vulnerability-database/cve-2024-0352/
---

# Likeshop FormImage 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jonNGO2oNenXiltsqw1Dp-u8lqxh2KcJu_dAlhg-TdHHwg0VMJF6eHqUhzh-cnD-jRBb8TlskOTcGUL9Qrkwbg348NcXDw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：SHOP++
- **收录日期**：2024-01-11
- **PoC 状态**：Not yet public

## 描述

Likeshop up to 2.5.7.20210311 存在一处安全漏洞，被分类为严重级别。该漏洞影响 HTTP POST 请求处理组件的 file server/application/api/controller/File.php 的函数 FileServer::userFormImage。攻击者可以通过对参数 file 的篡改来实现未受限的文件上传。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/techblog/detail/278
- https://m.freebuf.com/articles/web/389841.html
- https://www.lmboke.com/archives/likeshopren-yi-wen-jian-shang-chuan-lou-dong-cve-2024-0352
- https://cn-sec.com/archives/2399145.html
- https://blog.csdn.net/shelter1234567/article/details/135918508
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Likeshop/Likeshop-formimage%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://cn-sec.com/archives/2402015.html
- https://blog.csdn.net/maxiluo/article/details/135865768
- https://vuldb.com/zh/?id.250120
- https://cn-sec.com/archives/2398446.html
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=34541
- https://pentest-tools.com/vulnerabilities-exploits/likeshop-25720210311-arbitrary-file-upload_22452
- https://www.sentinelone.com/vulnerability-database/cve-2024-0352/
