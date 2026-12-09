---
title: Logbase堡垒机远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Logbase
published: '2024-12-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SmcgV_i2x3nAEwFY1eKUTgmku9irdaGIeBSff_93MMkcmEAinYz91anf6-HMhUq--7oE7EkwUS5ETXiPAMoPwNN-8w
references:
- https://www.secevery.com/toBugInfo?id=1866058930201608193
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%80%9D%E7%A6%8F%E8%BF%AA%E8%BF%90%E7%BB%B4%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%80%9D%E7%A6%8F%E8%BF%AA%E8%BF%90%E7%BB%B4%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FRCE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2548486.html
- https://peiqi.wgpsec.org/wiki/iot/%E6%80%9D%E7%A6%8F%E8%BF%AA/%E6%80%9D%E7%A6%8F%E8%BF%AA%20%E8%BF%90%E7%BB%B4%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20test_qrcode_b%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- http://119.45.47.125/index.php/2024/02/08/logbase/
- https://stack.chaitin.com/poc/detail/3442
- https://cn-sec.com/archives/2310235.html
- https://blog.csdn.net/Innocence_0/article/details/137512631
---

# Logbase堡垒机远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SmcgV_i2x3nAEwFY1eKUTgmku9irdaGIeBSff_93MMkcmEAinYz91anf6-HMhUq--7oE7EkwUS5ETXiPAMoPwNN-8w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Logbase
- **收录日期**：2024-12-09
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1866058930201608193
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%80%9D%E7%A6%8F%E8%BF%AA%E8%BF%90%E7%BB%B4%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%80%9D%E7%A6%8F%E8%BF%AA%E8%BF%90%E7%BB%B4%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FRCE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2548486.html
- https://peiqi.wgpsec.org/wiki/iot/%E6%80%9D%E7%A6%8F%E8%BF%AA/%E6%80%9D%E7%A6%8F%E8%BF%AA%20%E8%BF%90%E7%BB%B4%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20test_qrcode_b%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- http://119.45.47.125/index.php/2024/02/08/logbase/
- https://stack.chaitin.com/poc/detail/3442
- https://cn-sec.com/archives/2310235.html
- https://blog.csdn.net/Innocence_0/article/details/137512631
