---
title: 金蝶OA server_file 存在目录遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: 金蝶
product: 金蝶OA
published: '2021-12-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Y4j9MsOl61k0EVlUSKszIrKRsSE3W6y9obmzYA1wksOeLHJM2aenA8_H-theZAEW91wUDQUqdpj-YbnhMcCeWj6_Uyk6kxWc
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%87%91%E8%9D%B6OA-Apusic%E5%BA%94%E7%94%A8%E6%9C%8D%E5%8A%A1%E5%99%A8(%E4%B8%AD%E9%97%B4%E4%BB%B6)-server_file-%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://www.modb.pro/db/120388
- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E9%87%91%E8%9D%B6OA%20server_file%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/378536524
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E9%87%91%E8%9D%B6OA/%E9%87%91%E8%9D%B6OA%20server_file%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md?hash=6b2qz0V8
- https://cn-sec.com/archives/1716188.html
- https://www.duoweizhe.com/dwz_ldfx/48.html
- https://avd.aliyun.com/detail?id=AVD-2021-890093
- https://github.com/xinyisleep/pocscan/blob/main/%E9%87%91%E8%9D%B6OA-EAS%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86.py
---

# 金蝶OA server_file 存在目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y4j9MsOl61k0EVlUSKszIrKRsSE3W6y9obmzYA1wksOeLHJM2aenA8_H-theZAEW91wUDQUqdpj-YbnhMcCeWj6_Uyk6kxWc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：金蝶OA
- **收录日期**：2021-12-02
- **PoC 状态**：Not yet public

## 描述

金蝶EAS server_file 目录遍历漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%87%91%E8%9D%B6OA-Apusic%E5%BA%94%E7%94%A8%E6%9C%8D%E5%8A%A1%E5%99%A8(%E4%B8%AD%E9%97%B4%E4%BB%B6)-server_file-%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://www.modb.pro/db/120388
- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E9%87%91%E8%9D%B6OA%20server_file%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/378536524
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E9%87%91%E8%9D%B6OA/%E9%87%91%E8%9D%B6OA%20server_file%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md?hash=6b2qz0V8
- https://cn-sec.com/archives/1716188.html
- https://www.duoweizhe.com/dwz_ldfx/48.html
- https://avd.aliyun.com/detail?id=AVD-2021-890093
- https://github.com/xinyisleep/pocscan/blob/main/%E9%87%91%E8%9D%B6OA-EAS%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86.py
