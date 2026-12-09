---
title: phpMyAdmin /phpmyadmin/index.php 未授权访问漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: phpmyadmin
product: phpMyAdmin
published: '2025-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/H9Fk6pNsr6GlJUaSCnz21WrbccpqKdQEx8cObuY4RlV3E0AQsi9y6tuwqnuRX2MxrD4lSYok24Cf3r6nC1u6uc9MCjXw9Gmqy-w-dQ
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%AE%9D%E5%A1%94-phpmyadmin%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://www.leavesongs.com/PHP/baota-phpmyadmin-unauthentication-analysis.html
- https://www.cnblogs.com/hackmang/p/13550758.html
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/04-%E5%8E%82%E5%95%86%E6%BC%8F%E6%B4%9E/%E5%AE%9D%E5%A1%94/%E5%AE%9D%E5%A1%94%E9%9D%A2%E6%9D%BFphpMyAdmin%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E/
- http://www.ol4three.com/2020/09/12/WEB/Exploit/%E5%AE%9D%E5%A1%94%E9%9D%A2%E6%9D%BFphpmyadmin%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E/
- https://cloud.tencent.com/developer/article/1717973
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E5%AE%9D%E5%A1%94/%E5%AE%9D%E5%A1%94%20Phpmyadmin%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E/
- https://github.com/BaizeSec/bylibrary/blob/main/docs/%E6%BC%8F%E6%B4%9E%E5%BA%93/04-%E5%8E%82%E5%95%86%E6%BC%8F%E6%B4%9E/%E5%AE%9D%E5%A1%94/%E5%AE%9D%E5%A1%94%E9%9D%A2%E6%9D%BFphpMyAdmin%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/1684912
---

# phpMyAdmin /phpmyadmin/index.php 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H9Fk6pNsr6GlJUaSCnz21WrbccpqKdQEx8cObuY4RlV3E0AQsi9y6tuwqnuRX2MxrD4lSYok24Cf3r6nC1u6uc9MCjXw9Gmqy-w-dQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：phpMyAdmin
- **收录日期**：2025-07-25
- **PoC 状态**：Not yet public

## 描述

phpMyAdmin是一款流行的开源工具，用于通过Web界面管理MySQL和MariaDB数据库。phpMyAdmin的 /phpmyadmin/index.php 页面存在未授权访问漏洞，攻击者可以通过该漏洞在未授权的情况下访问数据库管理界面，从而可能导致敏感数据泄露或被篡改。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%AE%9D%E5%A1%94-phpmyadmin%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://www.leavesongs.com/PHP/baota-phpmyadmin-unauthentication-analysis.html
- https://www.cnblogs.com/hackmang/p/13550758.html
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/04-%E5%8E%82%E5%95%86%E6%BC%8F%E6%B4%9E/%E5%AE%9D%E5%A1%94/%E5%AE%9D%E5%A1%94%E9%9D%A2%E6%9D%BFphpMyAdmin%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E/
- http://www.ol4three.com/2020/09/12/WEB/Exploit/%E5%AE%9D%E5%A1%94%E9%9D%A2%E6%9D%BFphpmyadmin%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E/
- https://cloud.tencent.com/developer/article/1717973
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E5%AE%9D%E5%A1%94/%E5%AE%9D%E5%A1%94%20Phpmyadmin%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E/
- https://github.com/BaizeSec/bylibrary/blob/main/docs/%E6%BC%8F%E6%B4%9E%E5%BA%93/04-%E5%8E%82%E5%95%86%E6%BC%8F%E6%B4%9E/%E5%AE%9D%E5%A1%94/%E5%AE%9D%E5%A1%94%E9%9D%A2%E6%9D%BFphpMyAdmin%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/1684912
